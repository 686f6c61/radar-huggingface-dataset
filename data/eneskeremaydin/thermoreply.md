# EnesKeremAYDIN/ThermoReply

## Resumen

ThermoReply es un modelo de red neuronal recurrente (GRU) de una sola capa, entrenado con PyTorch y disenado para ejecutarse en el microcontrolador original de un termometro domestico de bajo coste (Xiaomi LYWSD03MMC B1.4). No es un modelo de lenguaje en el sentido convencional: clasifica fragmentos cortos de codigo Python en cinco respuestas fijas en ingles (`looks fine`, `division by zero`, `accessing an empty list`, `index out of range`, `not sure`). Su interes radica en demostrar inferencia neuronal real en hardware embebido sin acceso a nube, sin RAM externa y sin procesador auxiliar.

El modelo tiene 39.567 parametros entrenables, una capa GRU con 80 valores ocultos, embeddings de entrada de 16 dimensiones y un vocabulario de entrada de 360 IDs con alfabeto de salida de 127 caracteres. Genera respuestas caracter a caracter de forma autorregresiva, con un limite de 192 IDs de entrada y 40 IDs de salida. Cada peticion parte de un estado cero, sin historial conversacional.

Lo desarrolla EnesKeremAYDIN y se publica bajo licencia MIT. El checkpoint empaquetado registra 54.851 ejemplos de entrenamiento, semilla 43 y epoca 1, aunque no documenta la inicializacion ni pesos preentrenados externos. Es relevante como caso practico de TinyML y edge AI, no como alternativa a modelos generativos de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU de una sola capa, generacion a nivel de caracter |
| Parametros totales | 39.567 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 192 IDs de entrada; 40 IDs de salida |
| Tipos de cuantizacion | INT8 (firmware embebido); checkpoint FP32 para ejecucion local |
| Idiomas soportados | Ingles (respuestas fijas); entrada limitada a patrones Python soportados |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model_fp32.pt`), cabecera C (`model_int8.h`) |

## Arquitectura y entrenamiento

La red es una GRU de una sola capa con 80 valores ocultos, embeddings de entrada de 16 dimensiones y salida caracter a caracter. La tabla de parametros del autor desglosa: embedding de entrada 360x16 (5.760), pesos de entrada GRU (3x80)x16 (3.840), pesos recurrentes (3x80)x80 (19.200), sesgos GRU 2x3x80 (480), pesos de salida 127x80 (10.160) y sesgo de salida 127. Tras consumir la peticion y un token de inicio de respuesta, predice repetidamente un caracter, lo realimenta en el estado recurrente y se detiene en el token de fin o al alcanzar el limite de salida.

Los datos de entrenamiento se generan a partir de sintaxis Python acotada y se etiquetan con un oraculo de corpus restringido que comprueba patrones aritmeticos y de listas, sin ejecutar codigo arbitrario. Incluyen pares seguro/error, aritmetica constante, casos de listas e indices y casos no soportados. El tokenizador anade IDs estructurales para tamanos de contenedor, indices y deltas de bucle. El checkpoint liberado es byte a byte identico al candidato `structured-compositional-80-s43` del archivo privado del autor, con metadatos de 54.851 ejemplos, semilla 43, epoca 1 y `expanded=false`; no se documenta checkpoint inicializador ni pesos LLM externos. La seleccion de candidatos uso un conjunto de validacion congelado de 2.018 ejemplos.

## Capacidades

- Clasificacion de fragmentos cortos de Python en cinco clases de respuesta fijas en ingles.
- Generacion autorregresiva a nivel de caracter con estado recurrente fresco por peticion.
- Inferencia completa en el microcontrolador Telink original: embeddings, pasos recurrentes, puntuacion de salida y generacion greedy.
- Transporte de IDs de token por BLE desde el host Windows al MCU; el host solo normaliza la entrada y decodifica la salida.
- Cuantizacion INT8 para despliegue embebido con paridad numerica respecto a la referencia Windows.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No mantiene historial conversacional ni estado persistente entre peticiones.

## Casos de uso

- Demostracion educativa de TinyML: ilustra el ciclo completo de entrenamiento en PyTorch, cuantizacion INT8 y despliegue en un MCU comercial de bajo coste, util en cursos de edge AI.
- Validacion de pipelines de cuantizacion: sirve como banco de pruebas para verificar paridad numerica entre referencia FP32/INT8 en host y ejecucion en dispositivo, con comparacion de IDs de salida.
- Prototipado de asistentes embebidos acotados: muestra como disenar un clasificador de intenciones fijo que corre sin nube en hardware con recursos minimos.
- Investigacion en eficiencia energetica: permite medir latencia y consumo de inferencia neuronal en el MCU original de un termometro, sin RAM externa.
- Pruebas de integracion BLE: el flujo host-MCU con IDs de token acotados sirve para validar comunicacion y decodificacion en sistemas empotrados.
- Referencia de diseno de tokenizadores estructurales: el uso de IDs para tamanos de contenedor, indices y deltas de bucle es un patron reutilizable en modelos de tarea muy pequenos.
- Docencia sobre limitaciones de modelos generativos: ejemplifica por que un clasificador de tarea fija no debe confundirse con un interprete, linter o revisor de codigo.

## Benchmarks y rendimiento

| Evaluacion | Muestras | Resultado |
|---|---:|---:|
| Validacion congelada, Windows INT8 | 2.018 | 2.015 correctas; 3 errores |
| Holdout composicional, Windows INT8 | 173 | 166 correctas |
| Mismo holdout, MCU fisico | 173 | 166 correctas |
| Casos con issue en MCU | 60 | 0 falsos `looks fine` |
| Casos seguros en MCU | 108 | 6 falsas alarmas |
| Casos no soportados en MCU | 5 | 4 `not sure` correctas; 1 error confiado |

La puntuacion de 2.018 ejemplos informo la seleccion, por lo que no es una estimacion ciega final. El holdout composicional se separa por secuencia exacta de entrada, pero es pequeno y sintetico. La evidencia mas solida es la paridad de IDs de salida entre MCU y referencia Windows INT8 en todas las peticiones probadas, que demuestra paridad de ejecucion, no semantica.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula en GPU; el checkpoint FP32 ocupa menos de 1 MB.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna ejecuta el runner de Python.
- Cabe en cualquier GPU consumer y en cualquier CPU; el despliegue objetivo es el MCU Telink del termometro Xiaomi LYWSD03MMC B1.4.
- Opciones de despliegue: runner Python local con PyTorch (`inference.py`), firmware embebido con `model_int8.h`; no compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ThermoReply | 39.567 | 192 IDs entrada / 40 salida | Clasificacion fija de snippets Python | MIT | Hugging Face |
| Modelos TinyML de keyword spotting | no disponible | no disponible | Clasificacion de audio | variable | variable |
| Clasificadores de intenciones en MCU | no disponible | no disponible | Clasificacion de texto acotada | variable | variable |

No se dispone de datos de benchmarks comparables publicados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un interprete, linter, escaner de seguridad, revisor de codigo, chatbot ni sistema de decision en produccion; no ejecuta la entrada.
- `looks fine` solo significa que el modelo no eligio una clase de error aprendida; nunca debe usarse para aprobar codigo, sustituir tests ni tomar decisiones de seguridad.
- Soporte de entrada limitado a la tokenizacion y patrones de tarea descritos; no parsea semantica Python arbitraria.
- Sin historial conversacional ni estado persistente: cada peticion parte de estado cero.
- El holdout composicional es pequeno y sintetico; los ejemplos repetidos o de plantilla no son muestras independientes de Python real.
- La inicializacion del checkpoint es desconocida; no se documenta checkpoint inicializador ni su hash.
- Riesgo de alucinacion: 1 error confiado en casos no soportados y 6 falsas alarmas en casos seguros durante la auditoria en MCU.
- Licencia MIT permite uso comercial, pero el modelo no esta disenado ni validado para produccion.
- Idiomas: respuestas solo en ingles; no se documenta soporte multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/EnesKeremAYDIN/ThermoReply
- Paper de referencia GRU (Cho et al., 2014): https://arxiv.org/abs/1406.1078
- Paper de referencia GPT-2/GPT (Radford et al., 2019): https://arxiv.org/abs/2005.14165
