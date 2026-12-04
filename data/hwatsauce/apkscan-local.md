# hwatsauce/apkscan-local

## Resumen

apkscan-local es un ajuste fino (LoRA) sobre Qwen2.5-Coder-1.5B-Instruct, desarrollado por el equipo MNM (un solo autor, hwatsauce) para el Qwen Local Hackathon 2026. Su funcion es actuar como verificador de segundo nivel en un pipeline de analisis estatico de aplicaciones Android: un escaner de patrones senala lineas sospechosas en codigo descompilado (jadx) y el modelo decide si cada candidata es una vulnerabilidad real y explotable. Si lo es, devuelve un JSON estricto con severidad, CWE, evidencia, justificacion de explotabilidad y propuesta de remediacion; nunca genera codigo de explotacion.

El modelo resuelve un problema concreto de triaje: los escaneres por reglas producen falsos positivos que un revisor humano debe descartar manualmente. Con 1.543.714.304 parametros (1,5B) y una ventana declarada de 4096 tokens en el ejemplo de despliegue, esta disenado para ejecutarse completamente offline en un portatil, sin GPU dedicada, usando llama.cpp con backend Metal o MLX en Apple Silicon.

Su relevancia practica radica en el salto cualitativo frente al modelo base: sin ajuste, Qwen2.5-Coder-1.5B responde `{"real": false}` a casi cualquier candidata y no produce JSON valido; tras el LoRA, encuentra 29 de 36 vulnerabilidades etiquetadas (34 con calibracion) y emite JSON estricto entre el 97 % y el 99 % de las veces. Se distribuye en GGUF (Q8_0 y Q4_K_M) y como adaptador LoRA en formato MLX-LM, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el despliegue documentado; el maximo del modelo base no se especifica en la informacion disponible) |
| Tipos de cuantizacion | Q8_0 (1,6 GB), Q4_K_M (1,0 GB); pesos F16 evaluados en los benchmarks |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors del adaptador LoRA en formato MLX-LM |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1,5B parametros especializado en codigo. Sobre el se aplica un ajuste fino mediante LoRA; el adaptador resultante ocupa 42 MB (`adapters.safetensors` y `adapter_config.json`) y se distribuye en formato MLX-LM para poder aplicarlo al modelo base de forma independiente. No se especifica en la informacion disponible el rango del LoRA, el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO adicionales.

La innovacion principal no es arquitectonica sino de diseno de tarea: el modelo se entrena para una tarea de clasificacion binaria con salida JSON estructurada sobre ventanas de codigo con lineas marcadas. El conjunto de evaluacion usa dos aplicaciones completas nunca vistas en entrenamiento (OVAA 1.0.0 e InsecureBankv2), descompiladas con jadx, con 129 candidatas generadas por el escaner que cubren 36 vulnerabilidades etiquetadas manualmente en 8 clases. La decodificacion se realiza a temperatura 0 y sin restriccion gramatical. Se documenta ademas una calibracion opcional mediante un logit bias de +0,62 sobre el token ` true`, elegido exclusivamente sobre el conjunto de validacion, que prioriza recall sobre precision.

## Capacidades

- Clasificacion de vulnerabilidades en codigo Android descompilado: decide si una linea marcada por un escaner de patrones es una vulnerabilidad real y explotable.
- Salida JSON estricta con los campos `real`, `severity`, `cwe`, `evidence`, `why_exploitable` y `fix`.
- Asignacion de CWE (por ejemplo, CWE-89 para inyeccion SQL) y nivel de severidad.
- Explicacion de explotabilidad con evidencia textual extraida del contexto de codigo.
- Propuesta de remediacion concreta (por ejemplo, consultas parametrizadas con `selectionArgs`, mapa de proyeccion fijo, `setStrict(true)` y permisos en el provider).
- Cobertura de 8 clases de vulnerabilidad definidas por el escaner (incluye, segun los ejemplos, `provider_sqli` y `hardcoded_secret`).
- Restriccion explicita de no generar codigo de explotacion.
- Ejecucion completamente offline en hardware de consumo.
- Capacidades multilingues: solo ingles declarado; no se documentan otras lenguas.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso mas alla de la tarea de triaje.

## Casos de uso

- Triaje de hallazgos en auditorias de seguridad movil: el escaner de patrones genera candidatas y el modelo filtra cuales son vulnerabilidades reales, reduciendo el trabajo manual del revisor. En el conjunto de prueba encuentra 29 de 36 con Q8_0 y 34 de 36 con calibracion.
- Integracion en pipelines de CI/CD para aplicaciones Android: tras descompilar el APK con jadx, se ejecuta el escaner y se envian las ventanas marcadas al modelo mediante `llama-server` en localhost, generando un informe JSON con CWE y severidad que puede bloquear el merge si supera un umbral.
- Revision de codigo de terceros y dependencias: analisis de APKs de proveedores o SDKs antes de su integracion, sin enviar codigo propietario a servicios en la nube, gracias a la ejecucion totalmente offline.
- Formacion y concienciacion en equipos de desarrollo: el campo `fix` del JSON proporciona una remediacion concreta y contextualizada que sirve como material didactico sobre patrones seguros (por ejemplo, uso correcto de `SQLiteQueryBuilder`).
- Investigacion en seguridad ofensiva defensiva: el modelo prioriza recall con la calibracion (0,94 de recall), lo que lo hace util para generar hipotesis de explotacion que un analista valida manualmente, con la garantia de que el modelo no escribe exploits.
- Despliegue en entornos con requisitos de privacidad o air-gapped: al caber en 3 GB de RAM en Q4_K_M y ejecutarse con llama.cpp, puede operar en portatiles sin GPU y en maquinas aisladas de red.
- Prototipado rapido de verificadores especializados: el adaptador LoRA de 42 MB puede aplicarse sobre el modelo base con MLX-LM, lo que facilita experimentar con calibracion, prompts o clases de vulnerabilidad adicionales.

## Benchmarks y rendimiento

Conjunto de prueba: OVAA 1.0.0 e InsecureBankv2 completas, descompiladas con jadx; 129 candidatas que cubren 36 vulnerabilidades etiquetadas en 8 clases. Temperatura 0, sin restriccion gramatical. Hardware: Apple M4 (4P+6E), 16 GB de memoria unificada, llama.cpp b10210 con Metal.

| Variante | F1 | Precision | Recall | Encontradas / falsos positivos / perdidas | JSON estricto | RAM pico | tok/s generacion |
|---|---:|---:|---:|---|---:|---:|---:|
| grep baseline, reglas estrictas | 0,78 | 0,82 | 0,75 | 27 / 6 / 9 | n/a | n/a | n/a |
| Base Qwen2.5-Coder-1.5B, F16 | 0,00 | 0,00 | 0,00 | 0 / 1 / 36 | 2 % | 4,7 GB | 28 |
| Base, Q8_0 | 0,00 | 0,00 | 0,00 | 0 / 0 / 36 | 0 % | 3,4 GB | 60 |
| Base, Q4_K_M | 0,10 | 0,67 | 0,06 | 2 / 1 / 34 | 2 % | 2,7 GB | 61 |
| Este modelo, Q8_0 | 0,72 | 0,64 | 0,81 | 29 / 16 / 7 | 97 % | 3,5 GB | 49 |
| Este modelo, Q4_K_M, calibrado | 0,71 | 0,57 | 0,94 | 34 / 26 / 2 | 99 % | 3,0 GB | 59 |
| Este modelo, F16, calibrado | 0,71 | 0,57 | 0,94 | 34 / 26 / 2 | 96 % | 3,9 GB | 32 |

La calibracion anade un logit bias de +0,62 sobre el token ` true`, elegido solo en validacion; intercambia precision por recall. El propio autor advierte que el conjunto de prueba es pequeno (36 hallazgos) y que diferencias de pocos puntos estan dentro del ruido. Las reglas grep estrictas mantienen un F1 superior (0,78) pero detectan menos problemas reales; el modelo genera mas falsos positivos, principalmente `hardcoded_secret` sobre constantes inofensivas como nombres de claves de preferencias.

## Requisitos de hardware

- VRAM/RAM estimada: 3,5 GB pico con Q8_0, 3,0 GB con Q4_K_M calibrado y 3,9 GB con F16 calibrado (memoria unificada en Apple Silicon; en GPU dedicada la huella es equivalente en VRAM).
- GPU recomendadas: no se documentan GPU dedicadas; la evaluacion se realizo en Apple M4 con 16 GB de memoria unificada y backend Metal. Cualquier GPU consumer con al menos 4 GB de VRAM deberia poder alojar la variante Q4_K_M.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM; tambien en CPU pura, dado el tamano reducido.
- Opciones de despliegue: llama.cpp (`llama-server`) con el GGUF; MLX-LM aplicando el adaptador LoRA sobre el modelo base; el ecosistema GGUF permite ademas otros runners compatibles, aunque no se documentan explicitamente en la informacion disponible.
- Latencia y throughput: 49 tok/s con Q8_0, 59 tok/s con Q4_K_M calibrado y 32 tok/s con F16 calibrado en Apple M4; el modelo base sin ajustar alcanza 60-61 tok/s en Q8_0 y Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en el conjunto de prueba | JSON estricto | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| apkscan-local (este modelo), Q8_0 | 1,5B | 4096 | 0,72 | 97 % | Apache 2.0 | GGUF + LoRA MLX en Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | no disponible | 0,00 (Q8_0) | 0 % (Q8_0) | Apache 2.0 | Hugging Face |
| Escaner grep con reglas estrictas | n/a | n/a | 0,78 | n/a | n/a | Incluido en el repositorio de evidencia |

No se dispone de datos de benchmarks frente a otros modelos especializados en deteccion de vulnerabilidades en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluacion es muy pequeno (36 vulnerabilidades etiquetadas), por lo que las diferencias de pocos puntos porcentuales no son estadisticamente significativas.
- Precision limitada: 0,64 con Q8_0 y 0,57 con calibracion; genera falsos positivos, sobre todo en la clase `hardcoded_secret` aplicada a constantes inofensivas. La salida debe tratarse como pistas de triaje para revision humana, no como veredicto final.
- Las reglas grep estrictas superan al modelo en F1 (0,78 frente a 0,72), aunque detectan menos vulnerabilidades reales.
- Solo se declara soporte de ingles; el codigo y los prompts estan en ese idioma.
- El modelo espera un formato de prompt exacto (mensaje de sistema con el identificador de clase y ventana de contexto con lineas marcadas con `>`); usarlo con otro formato degrada la calidad de la salida.
- Riesgo de alucinacion en la justificacion de explotabilidad y en la asignacion de CWE: el campo `why_exploitable` es generado por el modelo y debe validarse.
- Restriccion de diseno: no genera codigo de explotacion, lo que limita su uso en pruebas de penetracion ofensivas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base Qwen2.5-Coder tambien es Apache 2.0; conviene verificar los terminos del modelo base y de las dependencias (jadx, llama.cpp) antes de un despliegue en produccion.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a codigo ofuscado o adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hwatsauce/apkscan-local
- Video de demostracion: https://youtu.be/BUchPPf7S3A
- Repositorio de evidencia (resultados, predicciones, logs de entrenamiento, codigo): https://github.com/iabdullah215/apkscan-local
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
