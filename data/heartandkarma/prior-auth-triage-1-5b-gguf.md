# heartandkarma/prior-auth-triage-1.5b-GGUF

## Resumen

prior-auth-triage-1.5b-GGUF es un ajuste fino mediante LoRA del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario heartandkarma, que convierte un caso sintetico de autorizacion previa (prior authorization) en un unico objeto JSON estricto con cuatro campos: veredicto, criterios no cumplidos, citas de politica CMS y bandera de seguridad del paciente. Resuelve un problema muy concreto del ambito administrativo sanitario estadounidense: la clasificacion de solicitudes de autorizacion previa en cuatro veredictos posibles (aprobar, denegar por falta de necesidad medica, suspender por documentacion incompleta o revocar una denegacion en apelacion), con salida estructurada y disciplina de esquema.

El modelo se distribuye en formato GGUF cuantizado (Q4_K_M de aproximadamente 986 MB y Q8_0 de aproximadamente 1646,6 MB), lo que permite ejecutarlo en CPU con llama.cpp u Ollama. Se basa en la arquitectura transformer densa de Qwen2.5, con 1.543.714.304 parametros y una ventana de contexto heredada del modelo base. La licencia es Apache-2.0 tanto para el modelo base como para el adaptador y los datos.

Su relevancia radica en que ofrece una linea base pequena, local y con esquema bloqueado para pipelines de triaje de autorizacion previa, ejecutable sin conexion y evaluable contra un benchmark publico. Es importante subrayar que se trata de un artefacto de evaluacion y prototipado entrenado exclusivamente con casos 100% sinteticos, no de un dispositivo medico ni de una herramienta para decisiones de cobertura reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), ajuste fino LoRA sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M (aprox. 986,0 MB) y Q8_0 (aprox. 1646,6 MB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (base, adaptador y datos) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso de tipo decoder-only, sobre el que se aplica un ajuste fino LoRA. El resultado se fusiona y se publica en formato GGUF para su uso con llama.cpp y Ollama. La tarea entrenada es la transformacion de un caso de autorizacion previa en un objeto JSON estricto con cuatro claves: `verdict` (con cuatro valores posibles: `approve`, `deny_medical_necessity`, `pend_missing_docs`, `appeal_overturn`), `missing_criteria` (hasta tres criterios de politica no cumplidos), `cms_policy_citations` (identificadores NCD/LCD proporcionados en el caso) y `patient_safety_flag` (booleano que indica riesgo de dano al paciente si se deniega o retrasa la solicitud).

El entrenamiento se realizo exclusivamente con casos 100% sinteticos generados por LLM y verificados mediante consenso ciego de dos modelos. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal no es arquitectonica sino de contrato de salida: el modelo aprende a emitir un JSON con esquema estricto y a evitar el sesgo de aprobacion por defecto que muestra el modelo base. La evaluacion se realizo con decodificacion greedy (`do_sample=false`, `max_new_tokens=192`) sobre 200 casos retenidos y excluidos del entrenamiento (zero-leakage).

## Capacidades

- Generacion de texto con salida estructurada en JSON estricto, limitada a la tarea de triaje de autorizacion previa.
- Clasificacion en cuatro veredictos: `approve`, `deny_medical_necessity`, `pend_missing_docs`, `appeal_overturn`.
- Extraccion de criterios de politica no cumplidos (`missing_criteria`, hasta tres).
- Eco de citas de politica CMS (NCD/LCD) presentes en el caso de entrada.
- Marcado de seguridad del paciente (`patient_safety_flag`) ante riesgo de dano por denegacion o retraso.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Prototipado de pipelines de triaje de autorizacion previa: el modelo convierte un caso sintetico en un JSON con veredicto y criterios no cumplidos, lo que permite construir y depurar la logica de enrutamiento de un sistema de gestion de solicitudes sin depender de APIs externas.
- Evaluacion comparativa de modelos (benchmark harness): al estar disenado contra un conjunto publico de 200 casos retenidos, sirve como linea base reproducible para medir modelos mas grandes o alternativos en la misma tarea.
- Puertas de integracion continua (CI gates): su salida JSON con esquema fijo y su ejecucion en CPU permiten incluirlo en pruebas automatizadas que verifiquen que un cambio en un pipeline no rompe el contrato de salida.
- Demostraciones y formacion internas: al ejecutarse localmente y sin conexion, permite ilustrar el flujo de triaje y el formato de salida esperado en sesiones de formacion o pruebas de concepto.
- Investigacion sobre disciplina de esquema en modelos pequenos: permite estudiar como un modelo de 1,5B aprende un contrato JSON estricto y evita el sesgo de aprobacion por defecto del modelo base.
- Pruebas de guardarrailes y validacion de salidas: su salida debe tratarse como texto no verificado, por lo que es util para probar capas de validacion de esquema, deteccion de alucinaciones y sistemas de alerta en entornos de desarrollo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), sobre el conjunto retenido PriorAuthBench de 200 casos (zero-leakage):

| Metrica | Base Qwen2.5-1.5B-Instruct | prior-auth-triage-1.5b | Delta |
|---|---|---|---|
| Exactitud de veredicto | 33,0% | 99,0% | 66,0% |
| Macro-F1 de veredicto (4 clases) | 0,2290 | 0,9900 | +0,7610 |
| Validez JSON | 100,0% | 100,0% | 0,0% |
| Validez de esquema JSON (4 claves, enums, tipos) | 100,0% | 100,0% | 0,0% |
| Tasa de falsa denegacion con riesgo de seguridad del paciente | 20,8% (10/48) | 0,0% (0/48) | -20,8% |
| Tasa global de falsa denegacion | 11,0% (11/100) | 1,0% (1/100) | -10,0% |
| Precision / recall de `patient_safety_flag` | 0,500 / 0,188 | 1,000 / 0,833 | no disponible |
| Token-F1 de `missing_criteria` | 0,120 | 0,579 | no disponible |

Detalle por clase del modelo ajustado sobre los 200 casos retenidos:

| Veredicto | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| `approve` | 1,000 | 0,980 | 0,990 | 50 |
| `deny_medical_necessity` | 0,962 | 1,000 | 0,980 | 50 |
| `pend_missing_docs` | 1,000 | 0,980 | 0,990 | 50 |
| `appeal_overturn` | 1,000 | 1,000 | 1,000 | 50 |

Exactitud por especialidad (modelo ajustado, 25 casos por especialidad): `advanced_imaging` 96,0%, `behavioral_health` 100,0%, `biologics_specialty_rx` 96,0%, `cardiology` 100,0%, `dme_prosthetics` 100,0%, `home_health` 100,0%, `oncology` 100,0%, `orthopedics_spine` 100,0%.

Evaluacion del archivo GGUF Q4_K_M distribuido, ejecutado mediante `llama-server` sobre un subconjunto estratificado de 48 casos de los mismos 200 retenidos:

| Q4_K_M GGUF | Valor |
|---|---|
| Filas evaluadas | 48 |
| Exactitud de veredicto | 100,0% |
| Macro-F1 de veredicto | 1,0000 |
| Validez de esquema JSON | 100,0% |
| Tasa de falsa denegacion con riesgo de seguridad del paciente | 0,0% |

El autor advierte que el 99% no equivale a una precision del 99% en el mundo real: los casos retenidos provienen del mismo generador sintetico que los de entrenamiento, sin ruido de OCR, sin paginas faltantes ni texto libre ambiguo. Asimismo, `cms_policy_citations` se copia del bloque de politica ya presente en el prompt, no se recupera de una base de datos de politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 986,0 MB y el Q8_0 aproximadamente 1646,6 MB; el modelo puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabe en cualquier GPU consumer con al menos 2 GB de memoria libre (por ejemplo, GTX 1650, RTX 3050 o superiores) para la cuantizacion Q8_0, y en GPUs integradas o CPU para Q4_K_M.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp (incluido `llama-server`) y Ollama; compatible con endpoints segun los tags del Hub.
- Latencia y throughput estimados: no disponible. El autor senala que la decodificacion en CPU de prompts largos es lenta, motivo por el cual el subconjunto Q4_K_M se limito a 48 casos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prior-auth-triage-1.5b-GGUF | 1,5B | no disponible | 99,0% exactitud de veredicto (declarado, sintetico) | apache-2.0 | Hugging Face, GGUF |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | no disponible | 33,0% exactitud de veredicto (declarado) | apache-2.0 | Hugging Face |
| Modelos generales de mayor tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos especializados en triaje de autorizacion previa, por lo que la comparativa se limita al modelo base y a la categoria generica de modelos generales.

## Limitaciones y advertencias

- Entrenado exclusivamente con casos 100% sinteticos generados por LLM; nunca ha visto un registro de paciente real, una politica de pagador real ni una carta de denegacion real.
- No es un dispositivo medico ni constituye asesoramiento clinico; no debe usarse para gestion de utilizacion en vivo ni para decisiones de cobertura.
- El 99% de exactitud no es extrapolable al mundo real: los casos de evaluacion comparten generador, plantillas de politica y estilo de frase con los de entrenamiento, sin ruido de OCR ni ambiguedad.
- `cms_policy_citations` se limita a copiar identificadores presentes en el prompt; no realiza recuperacion de politicas.
- La evaluacion del archivo Q4_K_M se realizo sobre solo 48 casos, por lo que uno o dos casos mueven la metrica varios puntos.
- Sesgos conocidos: no documentados en la informacion disponible; el modelo base puede arrastrar sesgos de sus datos de entrenamiento originales.
- Riesgo de alucinacion: toda salida debe tratarse como texto no verificado; el autor exige capas de validacion y guardarrailes propios.
- Limitacion idiomatica: solo ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso en produccion sanitaria exige revision de cumplimiento y supervision clinica licenciada.
- No sustituye a un revisor clinico licenciado ni a un programa de cumplimiento normativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/prior-auth-triage-1.5b-GGUF
- Dataset de evaluacion: https://huggingface.co/datasets/heartandkarma/prior-auth-claims-eval-200-sample
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
