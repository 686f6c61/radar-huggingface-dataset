# hareramray325/qwen2.5-coder-1.5b-xss

## Resumen

Qwen2.5-Coder-1.5B XSS Analyst es un adaptador LoRA (QLoRA) sobre el modelo base Qwen2.5-Coder-1.5B-Instruct, desarrollado por el usuario hareramray325. Su proposito es especializar un modelo de codigo pequeno en la deteccion de vulnerabilidades de cross-site scripting (XSS) en codigo fuente, devolviendo un informe JSON estructurado con fuentes, sinks, ruta de flujo de datos, contexto de salida, severidad, propuesta de correccion y prueba de concepto para pruebas autorizadas. Cubre codigo de Vue 3, Django y Spring Boot (Thymeleaf/JSP).

El modelo resuelve un problema concreto: integrar un analisis de seguridad de primera pasada en pipelines de revision de codigo sin depender de modelos grandes ni de servicios externos. Al estar construido sobre un modelo de 1.5B parametros, puede ejecutarse en hardware modesto, lo que lo hace atractivo para equipos que quieren un filtro automatizado previo a la revision humana.

Es relevante porque combina un modelo base ampliamente disponible (Qwen2.5-Coder-1.5B-Instruct) con un adaptador ligero (0.1 GB) entrenado especificamente para una tarea de seguridad, y porque publica un benchmark propio con conjuntos in-distribution y out-of-distribution, lo que permite evaluar su generalizacion real. El adaptador esta bajo licencia MIT y solo soporta ingles. El modelo base es de tipo transformer decoder-only con 1.5B parametros y una ventana de contexto de 32 768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA/QLoRA |
| Parametros totales | 1.5B (modelo base); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones estandar como GGUF, AWQ, GPTQ, pero no se documentan en la model card) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (entrenado con QLoRA) sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. El adaptador se distribuye como pesos PEFT en safetensors y debe combinarse con el modelo base en tiempo de inferencia. No se especifican en la model card el rango del adaptador, el numero de parametros entrenables ni la configuracion exacta de QLoRA.

El entrenamiento se realizo sobre el dataset hareramray325/xss-detection-bench, que incluye ejemplos sinteticos generados a partir de 20 plantillas de codigo en Vue 3, Django y Spring Boot (Thymeleaf/JSP). La model card menciona dos etapas: un adaptador "scan-only" entrenado solo para escaneo y este adaptador "chat/mix" que anade datos conversacionales de preguntas y respuestas sobre XSS. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se uso RLHF o DPO. La innovacion principal es el formato de salida: un informe JSON fundamentado (grounded) que cita fichero, linea y codigo existente en la entrada, con validacion automatica de que las referencias son reales.

## Capacidades

- Deteccion de vulnerabilidades XSS en codigo fuente de Vue 3, Django y Spring Boot (Thymeleaf/JSP).
- Generacion de informes JSON estructurados con fuentes, sinks, ruta de flujo de datos, contexto de salida, severidad, correccion propuesta y prueba de concepto.
- Citas fundamentadas (grounded): cada fichero, linea y fragmento de codigo citado existe en la entrada.
- Respuestas en prosa sobre preguntas de XSS en modo conversacional.
- Clasificacion del tipo de XSS y del contexto de salida en los verdaderos positivos.
- Generacion de payloads de prueba de concepto para pruebas de seguridad autorizadas.
- Capacidad de conversacion multi-turno (heredada del modelo base Instruct).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision ni audio en la model card.

## Casos de uso

- Revision de codigo en CI/CD: el modelo puede analizar ficheros de Vue, Django o Spring Boot en cada pull request y generar un informe JSON con vulnerabilidades XSS, integrándose como paso previo a la revision humana. Su formato de salida validado (97-100% de JSON valido) facilita el parseo automatico.
- Primera pasada en auditorias de seguridad: un analista puede pasar fragmentos de codigo al modelo para obtener una lista de posibles sinks y fuentes XSS con severidad y correccion propuesta, reduciendo el tiempo de triaje manual.
- Formacion y concienciacion en seguridad: el modo conversacional permite explicar por que un fragmento de codigo es vulnerable, que contexto de salida lo hace explotable y como corregirlo, con respuestas en prosa fundamentadas.
- Generacion de pruebas de concepto para pentesting autorizado: el modelo produce payloads de PoC para los hallazgos, limitados a sistemas propios o con autorizacion explicita, lo que acelera la validacion de vulnerabilidades.
- Analisis de codigo legacy: en proyectos con plantillas Django o Thymeleaf antiguas, el modelo puede identificar usos de `mark_safe`, `v-html` o atributos sin comillas que introducen riesgo XSS, aunque con limitaciones en patrones no vistos.
- Integracion en herramientas de SAST: al ser un adaptador ligero (0.1 GB) sobre un modelo de 1.5B, puede desplegarse en un servidor modesto o incluso en local para complementar analizadores estaticos tradicionales con explicaciones en lenguaje natural.
- Asistente de correccion: dado un hallazgo, el modelo propone una correccion concreta y explica el contexto de salida afectado, util para desarrolladores que no son expertos en seguridad.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente). El adaptador comparado es la columna "chat/mix"; se incluyen el modelo base y un adaptador "scan-only" como referencia.

Conjunto out-of-distribution (36 ejemplos escritos a mano, patrones que el generador de entrenamiento no produce):

| Metrica | Modelo base | Scan-only | Este adaptador |
|---|---|---|---|
| JSON valido | 66,7% | 97,2% | 97,2% |
| Citas fundamentadas (grounded) | 22,2% | 66,7% | 83,3% |
| Precision de deteccion | 41,7% | 55,6% | 58,3% |
| Recall | 100% | 64,7% | 70,6% |
| Tasa de falsos positivos (menor es mejor) | 90,0% | 50,0% | 50,0% |
| Linea del sink (en verdaderos positivos) | 64,3% | 100% | 100% |
| Precision del tipo de XSS | 42,9% | 54,5% | 75,0% |
| Precision del contexto de salida | 35,7% | 81,8% | 83,3% |

Conjunto de test sintetico reservado (593 ejemplos, mismas 20 plantillas que el entrenamiento):

| Metrica | Modelo base | Scan-only | Este adaptador |
|---|---|---|---|
| JSON valido | 65,3% | 100% | 100% |
| Citas fundamentadas (grounded) | 13,7% | 99,3% | 100% |
| Precision de deteccion | 43,0% | 100% | 86,0% |
| Recall | 97,5% | 100% | 87,0% |
| Tasa de falsos positivos (menor es mejor) | 87,5% | 0% | 15,8% |
| Linea del sink / tipo / contexto (verdaderos positivos) | 75,1 / 61,2 / 38,8% | 100 / 100 / 100% | 100 / 100 / 100% |

El autor advierte que en el conjunto OOD cada ejemplo mueve una metrica unos 3 puntos, por lo que las diferencias pequenas deben leerse como ruido. El adaptador scan-only obtiene puntuaciones casi perfectas en el test sintetico porque aprendio las plantillas de entrenamiento, no porque tenga capacidad general de deteccion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en FP16 requiere aproximadamente 3 GB de VRAM; en cuantizacion de 8 bits, unos 1,5-2 GB; en 4 bits, alrededor de 1 GB. El adaptador LoRA anade una sobrecarga minima (repo de 0.1 GB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar el modelo base en cuantizacion. Para FP16 sin cuantizar, se recomienda una RTX 3060, RTX 4060 o superior. Para despliegue en servidor, A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en tarjetas como RTX 3050, RTX 3060, RTX 4060, RTX 4090 o incluso en CPU con llama.cpp en cuantizacion 4 bits.
- Opciones de despliegue: el adaptador es PEFT, por lo que requiere cargar el modelo base con la libreria transformers y PEFT, o fusionar el adaptador y exportar a GGUF para llama.cpp u Ollama. Tambien puede servirse con vLLM o TGI tras fusionar los pesos. No se documentan recetas especificas de despliegue en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B XSS (este) | 1.5B + LoRA | 32 768 | Deteccion XSS especializada (Vue, Django, Spring Boot) | MIT | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B | 32 768 | Generacion de codigo general | Apache 2.0 (modelo base) | Hugging Face |
| Adaptador scan-only del mismo autor | 1.5B + LoRA | 32 768 | Deteccion XSS sin modo conversacional | no disponible | Referenciado en la model card, no se enlaza un repo independiente |

No se dispone de datos de benchmarks de modelos comparables de deteccion XSS en la informacion proporcionada. La comparativa se limita al modelo base y al adaptador scan-only del mismo autor, con los datos de las tablas de benchmarks anteriores.

## Limitaciones y advertencias

- Aproximadamente la mitad del codigo seguro se marca como vulnerable en patrones no vistos (tasa de falsos positivos del 50% en OOD). El modelo reacciona a APIs peligrosas como `v-html` o `mark_safe` sin comprobar si la entrada esta controlada por el atacante o ya saneada.
- No detecta sinks de URL `javascript:` no vistos, como `src` de iframe o `format_html` construyendo un `href`.
- Falla en Vue `:href` y `v-html` alimentados desde `route.query`, y marca como vulnerable la salida autoescapada segura de Django (34 de 41 casos), tres patrones que el adaptador scan-only si maneja.
- Las respuestas en prosa siguen plantillas fijas, ya que los datos conversacionales se generaron a partir de plantillas; son precisas pero guionizadas.
- Rechaza en exceso algunas peticiones legitimas de codigo de explotacion en chat libre; para obtener una prueba de concepto es mas fiable escanear el codigo.
- Solo soporta ingles.
- Uso exclusivo para educacion y pruebas de seguridad autorizadas; los payloads generados solo deben usarse en sistemas propios o con autorizacion explicita.
- El modelo debe tratarse como una primera pasada para revision humana, no como un analizador definitivo.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente.
- La licencia MIT del adaptador no exime de cumplir la licencia del modelo base (Apache 2.0 para Qwen2.5-Coder-1.5B-Instruct).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hareramray325/qwen2.5-coder-1.5b-xss
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset de benchmark: https://huggingface.co/datasets/hareramray325/xss-detection-bench
- Repositorio de codigo, entrenamiento y evaluacion: https://github.com/hareramray/qwen-cyber
