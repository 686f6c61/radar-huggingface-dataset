# FactorialGenrativeModals/pascal-0

## Resumen

Pascal 0 es una redistribución renombrada y reconfigurada mediante prompt del modelo Ternary-Bonsai-2-2B de Prism ML, publicado por el usuario FactorialGenrativeModals. No se trata de un modelo base original: los pesos son los mismos que los de `prism-ml/Ternary-Bonsai-2-2B-gguf`, bajo licencia Apache 2.0, pero se redistribuyen con un nombre nuevo, un system prompt propio y unos valores de inferencia modificados (thinking desactivado por defecto, contexto limitado a 4096 tokens y temperatura baja).

El modelo tiene 1.881.825.088 parámetros (aproximadamente 1,9B) y se distribuye en formato GGUF con cuantización ternaria Q2_0, lo que reduce el peso del repositorio a unos 0,9 GB. Está pensado como el miembro más pequeño y rápido de la familia Pascal: un asistente on-device capaz de ejecutarse en hardware modesto, incluso en CPU, con velocidades medidas de entre 53 y 86 tokens por segundo en las pruebas del autor.

Su relevancia es doble. Por un lado, ejemplifica la tendencia de modelos ultracomprimidos en 2 bits orientados a inferencia local; por otro, sirve como caso práctico de redistribución derivada: renombrar pesos ajenos, añadir un system prompt y ajustar los defaults de inferencia. El modelo base soporta contexto de hasta 262K tokens, visión mediante proyector `mmproj.gguf` y uso de herramientas, aunque los defaults de Pascal 0 recortan el contexto a 4096 tokens por velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la del modelo base Ternary-Bonsai-2-2B; detalles no disponibles) |
| Parametros totales | 1.881.825.088 (aprox. 1,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262K en el modelo base; 4096 tokens en los defaults de Pascal 0 |
| Tipos de cuantizacion | Q2_0 (ternaria, 2 bits); no se aplica cuantizacion adicional |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`pascal-0-2B-Q2_0.gguf`, `mmproj.gguf`) |

## Arquitectura y entrenamiento

Pascal 0 no aporta entrenamiento propio: es una redistribución de los pesos de `prism-ml/Ternary-Bonsai-2-2B-gguf`, ya cuantizados en ternario Q2_0. La model card no detalla la arquitectura interna del modelo base (número de capas, dimensión oculta, mecanismo de atención, composición del dataset o uso de RLHF/DPO), por lo que esos datos deben considerarse no disponibles en esta ficha. Lo que sí se documenta es el renderizador y parser utilizados: el modelo emplea el formato `qwen3.5`, lo que exige Ollama 0.40.6 o superior y una build reciente de llama.cpp con soporte para qwen3.5 y ternary Bonsai.

La innovación práctica de esta distribución no está en los pesos, sino en la configuración de inferencia. El autor desactiva el thinking extendido por defecto (`think: false` o `--hidethinking`), recorta el contexto de 262K a 4096 tokens, fija temperatura baja y un límite de `num_predict`, y añade un system prompt conciso que reduce el coste de procesamiento del prompt. El propio autor reconoce el compromiso: con thinking desactivado, `17 * 23` devuelve `491` en 0,7 s y 4 tokens; con thinking activado devuelve `391` en 13 s y 165 tokens. Es decir, el modo rápido no garantiza corrección aritmética.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Razonamiento extendido opcional mediante etiquetas think, activable con `think: true` en la API o eliminando `--hidethinking` en la CLI de Ollama.
- Visión: soporta entrada de imágenes a través del proyector `mmproj.gguf`, siempre que el runtime sea compatible.
- Tool calling / function calling, heredado del modelo base.
- Generación de código básico: en las pruebas del autor produce funciones Python sencillas, como una suma de listas.
- Aritmética simple y respuestas factuales de una palabra (por ejemplo, capitales), con velocidad alta en modo sin thinking.
- Identidad configurada por system prompt: responde como Pascal 0 y se le instruye a no reclamar ser Qwen, ChatGPT u otro modelo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente on-device en hardware modesto: con 0,9 GB de pesos y velocidades de 53-86 tok/s en CPU, encaja en portátiles sin GPU dedicada, mini-PC o entornos de borde donde no cabe un modelo mayor.
- Respuestas rápidas de tipo lookup: preguntas factuales simples (capitales, definiciones cortas, conversión de unidades) se resuelven en pocos tokens con thinking desactivado.
- Clasificación y etiquetado de texto en pipelines locales: su baja latencia y tamaño permiten procesar lotes de textos cortos en CPU sin depender de la nube.
- Prototipado de agentes con tool calling: sirve para validar flujos de function calling y multi-step reasoning antes de migrar a un modelo mayor, gracias a que hereda el soporte de herramientas del base.
- Descripción de imágenes en entornos con recursos limitados: con `mmproj.gguf` y un runtime compatible, puede generar pies de foto o extraer texto de imágenes sencillas.
- Generación de código auxiliar: snippets cortos, como funciones de una línea o scripts de limpieza, útiles en asistentes de editor o tareas de automatización ligera.
- Enseñanza y demostraciones de cuantización ternaria: su tamaño permite experimentar con inferencia en 2 bits y comparar el efecto del thinking en la precisión aritmética.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo reporta mediciones locales en CPU con thinking desactivado:

| Prompt | Resultado | Velocidad |
|---|---|---|
| Who are you? Answer in one sentence. | "I am Pascal 0." | 57,2 tok/s |
| What is 17*23? Answer with the number only. | "491" (incorrecto) | 64,6 tok/s |
| What is the capital of France? One word. | "Paris" | 86,4 tok/s |
| Write a Python function that returns the sum of a list. | Función `sum_list` correcta | 53,2 tok/s |

Con thinking activado, `17 * 23` devolvió `391` (también incorrecto) en 13 s y 165 tokens. El autor advierte que estas cifras proceden de una única máquina y variarán según el hardware.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para los pesos Q2_0; con overhead de contexto y runtime, cabe holgadamente en 2 GB.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; no requiere A100 ni H100. Funciona en CPU sin GPU.
- Consumer GPU: sí, en cualquier tarjeta moderna (GTX 1050 Ti, RTX 3050, RTX 4090, etc.), aunque el modelo no aprovecha la potencia de las GPU grandes.
- Opciones de despliegue: Ollama 0.40.6 o superior (renderer qwen3.5) mediante el `Modelfile` incluido; llama.cpp reciente con soporte qwen3.5 y ternary Bonsai; el tag `endpoints_compatible` sugiere compatibilidad con endpoints estilo API.
- Latencia y throughput: 53-86 tok/s en CPU con thinking desactivado según el autor; con thinking activado, latencias de varios segundos por respuesta (13 s para 165 tokens en el ejemplo de aritmética).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pascal 0 | 1,9B | 4096 por defecto (262K en base) | Q2_0 ternaria | Apache 2.0 | GGUF en HF, Ollama, llama.cpp |
| prism-ml/Ternary-Bonsai-2-2B | 1,9B | 262K | Q2_0 ternaria | Apache 2.0 | GGUF en HF |
| Modelos densos de 2B en FP16 (p. ej., familias Qwen o Llama de 2B) | aprox. 2B | variable | FP16 / INT8 / INT4 | variable | variable |

La comparación directa más relevante es con el modelo base: Pascal 0 comparte pesos con Ternary-Bonsai-2-2B, pero recorta contexto, desactiva thinking por defecto y añade identidad propia. Frente a modelos densos de 2B en FP16, la ventaja es el tamaño (0,9 GB frente a varios GB) y la velocidad en CPU; la desventaja es la pérdida de calidad inherente a la cuantización ternaria. No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantización ternaria de 2 bits sacrifica calidad: se esperan errores factuales y aritméticos, como demuestra el fallo en `17 * 23` incluso con thinking activado.
- El system prompt fija identidad y estilo, pero no mejora la fiabilidad factual del modelo.
- El modo rápido por defecto (thinking desactivado) es más propenso a errores en matemáticas, lógica y código; para tareas donde la corrección importa, hay que activar thinking y aceptar mayor latencia.
- La visión requiere `mmproj.gguf` y un runtime compatible; sin él, la entrada de imágenes no funciona.
- El contexto por defecto es de 4096 tokens, muy inferior a los 262K del modelo base; ampliarlo exige cambiar la configuración y aumenta el coste.
- No se detallan sesgos conocidos ni idiomas soportados; al ser una redistribución sin evaluación propia, se heredan los sesgos del modelo base, que no están documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero exige mantener los avisos de atribución a Prism ML recogidos en `LICENSE` y `NOTICE`.
- Es un derivado no afiliado ni respaldado por Prism ML; el nombre "Pascal 0" no debe confundirse con un modelo original.
- Las cifras de velocidad proceden de una sola máquina CPU y no son extrapolables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FactorialGenrativeModals/pascal-0
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-gguf
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
