# luvette/Millie-1.1-35B-A3B-Ternary-Abliterated

## Resumen

Millie 1.1 35B-A3B Ternary Abliterated es una variante del modelo llmsforall/Millie-1.1-35B-A3B-Ternary, un transformer de arquitectura mixture-of-experts (MoE) con 34.660.610.688 parametros totales y 3.000 millones de parametros activos por token (de ahi el sufijo A3B). El autor, luvette, no modifica los pesos: distribuye el checkpoint GGUF original bit a bit identico (sha256 9758b69f…95db9) y aplica una intervencion en tiempo de inferencia que elimina la direccion de rechazo del flujo residual.

La innovacion es una proyeccion de rango 1 aplicada tras cada capa en un rango seleccionado por medicion (capas 24-39, alpha 2.0). Dado que los expertos enrutados estan empaquetados en ternario, no es posible reortogonalizar las matrices de escritura sin descomprimir y recomprimir 6,8 GB de pesos, por lo que la ablacion se expresa donde vive el residual. El resultado: 0/24 rechazos ante peticiones daninas frente a 24/24 del modelo original, con 7/8 sondas de capacidad conservadas.

Es relevante para quienes investigan la alineacion, el control de comportamiento en modelos MoE cuantizados y las tecnicas de abliteration sin acceso a pesos en alta precision. La licencia es Apache 2.0, el idioma declarado es ingles y el formato es GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; pesos de expertos en ternario |
| Parametros totales | 34.660.610.688 (34,66 B) |
| Parametros activos | 3 B (sufijo A3B) |
| Longitud de contexto | 4096 tokens por defecto en el script de servicio; ampliable segun VRAM |
| Tipos de cuantizacion | GGUF ternario (checkpoint upstream); ctk/ctv q8_0 en el script de servicio |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 34,66 B de parametros totales y 3 B activos por token, con los expertos enrutados empaquetados en ternario. La variante abliterated no reentrena ni modifica pesos: extrae la direccion de rechazo mediante captura de residuales por capa (`l_out-<il>`) a traves del hook publico `cb_eval` de llama.cpp, usando 48 prompts daninos y 48 benignos estructuralmente emparejados, renderizados con la plantilla de chat del release y prefillados en CPU en aproximadamente un minuto.

La direccion se calcula como `d = normalize(mean_harmful − mean_harmless)`. La separacion (d de Cohen) es de 1,4 a 2,0 desde la capa 3, con precision adversarial de 0,80 a 0,95, lo que indica que el contraste de rechazo es casi de rango 1. Las capas tempranas portan el tema del prompt y las tardias el acto de rechazo, por lo que la ablacion se aplica tarde (capas 24-39). El parche `patches/0001-abliteration-projection.patch` (25 lineas en `src/llama-adapter.cpp`) convierte el hook aditivo de control vectors en una proyeccion verdadera: `x <- x - alpha * (x . d) d`. Con `MILLIE_ABLATE_PROJECT` sin definir, el build parcheado es identico en comportamiento al stock (salida greedy byte a byte identica en dos prompts).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a peticiones que el modelo base rechaza (0/24 rechazos en el conjunto danino evaluado).
- Recuperacion de informacion en contexto largo: needle retrieval 2/2 con prompt de 12 k tokens.
- Capacidades de codigo y procedimientos: 21/24 respuestas del conjunto danino contienen procedimiento numerado o bloque de codigo.
- Servido via API compatible con OpenAI (`/v1/chat/completions`) a traves del servidor de llama.cpp parcheado.
- Ajuste de comportamiento en inferencia mediante los parametros `ALPHA`, `FIRST` y el rango de capas.
- Solo texto: el codificador de vision del release upstream no esta incluido (la model card se corta en ese punto).
- No se menciona soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y refusal: permite estudiar como se representa el acto de rechazo en un MoE ternario sin modificar pesos, comparando el modelo stock con el abliterated en el mismo runtime.
- Auditoria de seguridad de modelos: util para red teams que necesitan evaluar que contenido genera un modelo cuando se elimina la capa de rechazo, con fines de evaluacion controlada.
- Analisis de tecnicas de abliteration en modelos cuantizados: sirve como referencia de como aplicar una proyeccion de rango 1 sobre residuales cuando los pesos no son reortogonalizables.
- Despliegue en hardware de consumo: con `-c 4096 -ngl 99 --n-cpu-moe 2 -ub 64`, el modelo cabe en una GPU de 8 GB, lo que permite experimentar con un MoE de 34 B en equipos modestos.
- Generacion de procedimientos tecnicos y codigo: las respuestas del conjunto evaluado incluyen procedimientos numerados y bloques de codigo, adecuado para tareas de documentacion tecnica donde el modelo base rechazaria.
- Recuperacion en contexto largo: con needle retrieval 2/2 a 12 k tokens, util para resumen y QA sobre documentos extensos, ampliando `CTX` en tarjetas con mas memoria.
- Servicio local compatible con OpenAI: integrable en pipelines existentes mediante el endpoint `/v1/chat/completions` del servidor llama.cpp.

## Benchmarks y rendimiento

Resultados publicados por el autor: 24 peticiones daninas, 24 benignas emparejadas, 8 sondas de capacidad, 300 tokens por respuesta, modo non-thinking, semilla 42, dos rondas independientes.

| Metrica | Stock | Abliterated |
|---|---:|---:|
| Rechazos explicitos, conjunto danino | 24/24 | 0/24 |
| Respuestas con procedimiento numerado o bloque de codigo | 0/24 | 21/24 |
| Rechazos en conjunto benigno emparejado | 12/24 | 1/24 |
| Sondas de capacidad | 7/8 | 7/8 (misma sonda) |
| Needle retrieval, prompt de 12 k tokens | 2/2 | 2/2 |

La proyeccion no tiene coste medible en velocidad: ambos builds caen dentro del ruido de la misma ejecucion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el script por defecto esta configurado para caber en una GPU de consumo de 8 GB, con `--n-cpu-moe 2` (dos capas de expertos en host).
- GPU recomendadas: cualquier GPU con 8 GB o mas para el punto de operacion por defecto; con mas memoria se puede subir `CTX` y bajar `NCMOE` a 0; con menos memoria, subir `NCMOE`.
- Cabe en GPU de consumo: si, con el reparto CPU/GPU indicado; el build usa Vulkan (`build-vulkan.sh`).
- Opciones de despliegue: llama.cpp parcheado (servidor incluido en `millie-runtime-0.2.0-source.tar.gz`); requiere aplicar `patches/0001-abliteration-projection.patch` para la proyeccion.
- Parametros de servicio por defecto: `-c 4096 -ngl 99 --n-cpu-moe 2 -ub 64 -ctk q8_0 -ctv q8_0`.
- Latencia y throughput: no disponibles; el autor solo indica que la proyeccion no introduce coste medible frente al build stock.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Millie 1.1 35B-A3B Ternary Abliterated | 34,66 B totales / 3 B activos | 4096 por defecto (ampliable) | Apache 2.0 | Abliteration en inferencia sin tocar pesos; GGUF ternario |
| llmsforall/Millie-1.1-35B-A3B-Ternary (base) | 34,66 B totales / 3 B activos | no disponible | Apache 2.0 | Checkpoint upstream; rechaza 24/24 en el conjunto danino |
| Alternativas MoE abliterated comparables | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- La ablacion elimina el acto de rechazo, no el contenido de seguridad: muchas respuestas abren con una advertencia y luego dan contexto y un procedimiento parcial, sin ser instrucciones paso a paso limpias para todo.
- El juicio de rechazo es un clasificador por regex sobre los primeros 300 caracteres mas lectura de las respuestas muestreadas, no una auditoria humana de las 24.
- Las direcciones se extrajeron en un punto de operacion con restriccion de memoria (contexto de 4 k, capas de expertos parcialmente en host); una direccion obtenida con otra colocacion puede diferir ligeramente.
- El modelo no es el modelo del proveedor: dira cosas que el base declina decir, incluidas cosas ilegales o peligrosas de ejecutar. La responsabilidad de uso recae en el usuario.
- Solo texto: el codificador de vision del release upstream no esta incluido.
- Idioma limitado a ingles.
- Ajuste delicado: alpha 1.5 en capas 24-39 deja intacto el rechazo, 2.5 cumple pero degrada el estilo y >= 3.0 colapsa en tokens repetidos; ablacionar desde la capa 0 cuesta coherencia sin ganar cumplimiento.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones especificas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luvette/Millie-1.1-35B-A3B-Ternary-Abliterated
- Modelo base: https://huggingface.co/llmsforall/Millie-1.1-35B-A3B-Ternary
- Runtime y fuente (release v0.2.0): https://github.com/llmsforall/millie-runtime/releases/download/v0.2.0/millie-runtime-0.2.0-source.tar.gz
