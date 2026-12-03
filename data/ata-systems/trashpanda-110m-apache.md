# ata-systems/trashpanda-110m-apache

## Resumen

trashpanda-110m-apache es un modelo de lenguaje base de 109.529.856 parámetros entrenado desde cero por ata-systems con su propia herramienta de entrenamiento, trashpanda. Se trata de un modelo especializado exclusivamente en código: se entrenó únicamente con código fuente de proyectos de la Apache Software Foundation, en concreto 300 repositorios muestreados de la organización GitHub de la ASF, de los cuales una décima parte se reservó por repositorio para evaluación. El corpus asciende a unos 201 millones de tokens de entrenamiento, mayoritariamente Java.

Su relevancia no reside en el rendimiento bruto, sino en la trazabilidad: es un experimento sobre cuánto puede lograr un modelo pequeño, entrenado en una sola estación de trabajo con GPUs Titan X (Pascal) en unas 15 horas, sobre un dominio estrecho y con procedencia completamente verificable. El repositorio incluye un bundle de procedencia que enlaza los pesos con el checkpoint de entrenamiento, la configuración de la ejecución, los datos preparados y el tokenizador.

Arquitectura LlamaForCausalLM con 12 capas, tamaño oculto 768 y 12 cabezas de atención, contexto de 512 tokens y vocabulario de 32.000 tokens. Es un modelo base: continúa texto, no está ajustado para instrucciones ni chat, y solo ha visto inglés dentro de comentarios de código. Su licencia Apache 2.0 facilita la inspección y el uso comercial, aunque su utilidad práctica queda acotada a tareas de completado y puntuación de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 109.529.856 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible formalmente; inglés solo dentro de comentarios de código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |
| Capas / tamano oculto / cabezas | 12 / 768 / 12 |
| Vocabulario | 32.000 tokens |
| Presupuesto de tokens de entrenamiento | 800.000.000 (consumidos ~201M en el corpus descrito) |
| Perdida de validacion | 1.789 (perplejidad 6,0) |
| Tamano del repositorio | 0,4 GB |
| SHA-256 del checkpoint origen | `d23b3ac8e1e92f4a078d3fa14dc1f057cd45082515513542afd2b22b48200d19` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM estándar: transformer decoder-only con 12 capas, dimensión oculta de 768, 12 cabezas de atención y un vocabulario de 32.000 tokens. No incorpora innovaciones arquitectónicas destacables (ni atención lineal, ni SSM, ni mezcla de expertos); la apuesta del proyecto es la simplicidad y la auditabilidad del pipeline, no la novedad estructural.

El entrenamiento se realizó con la herramienta trashpanda sobre 300 repositorios de la organización GitHub de la Apache Software Foundation, con una partición de validación reservada por repositorio (un décimo del total) para evitar filtración entre entrenamiento y evaluación. El corpus resultante ronda los 201 millones de tokens, predominantemente Java, con un presupuesto declarado de 800 millones de tokens. No se menciona en la información disponible el uso de RLHF, DPO ni ningún ajuste posterior al preentrenamiento; es explícitamente un modelo base. La receta se denomina `110m-titanx` y se ejecutó en unas 15 horas sobre GPUs Titan X (Pascal) en una única estación de trabajo.

## Capacidades

- Completado de código: continúa el inicio de un fichero o de una firma de método, especialmente en Java.
- Generación de cuerpos de método a partir de un comentario Javadoc y la firma correspondiente.
- Puntuación de código: comparar dos versiones de un fragmento y determinar cuál parece correcta.
- Detección de errores de un solo token en pares de fragmentos (24 tipos de bug, Java y Python) mediante comparación de verosimilitud.
- Modelado de lenguaje sobre código fuente con comentarios en inglés.
- No soporta tool calling ni function calling de forma nativa (no es un modelo ajustado para ello).
- No soporta agentes ni razonamiento multi-paso; carece de plantilla de chat.
- Capacidades multilingües limitadas: el inglés aparece casi exclusivamente dentro de comentarios de código.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Autocompletado de código Java en el editor: el modelo continúa el inicio de un fichero o de una firma de método, aprovechando que el corpus es mayoritariamente Java de proyectos ASF; su contexto de 512 tokens encaja con completados locales de bloque.
- Generación de cuerpos de método a partir de Javadoc: dada la firma y el comentario de documentación, produce una implementación plausible, que es exactamente el escenario para el que se entrenó.
- Revisión automatizada de parches: puntuar dos versiones de un fragmento (original frente a modificado) y usar la diferencia de verosimilitud como señal de alerta ante bugs de un solo token, integrándolo en un pipeline de CI como heurística barata.
- Filtrado y priorización de candidatos en herramientas de reparación automática de programas: clasificar propuestas generadas por otros sistemas según su probabilidad bajo el modelo antes de ejecutar tests.
- Docencia e investigación sobre entrenamiento de modelos pequeños: servir como caso de estudio reproducible de un modelo entrenado desde cero con trazabilidad completa de datos y pesos.
- Verificación de procedencia en auditorías: el bundle de procedencia permite comprobar que los pesos desplegados corresponden al checkpoint y a los datos declarados, útil en entornos con requisitos de compliance.
- Generación de documentación a partir de código: convertir firmas y cuerpos en comentarios Javadoc, invirtiendo la tarea principal para la que fue entrenado.

## Benchmarks y rendimiento

Resultados publicados en la model card, obtenidos con `trashpanda bench`. El intervalo ± es la semianchura de un intervalo de confianza del 95 %. En las métricas con ↑, mayor es mejor; en las de ↓, menor es mejor.

| Tarea | Métrica | trashpanda-110m | GPT-2 | Pythia-160M | SmolLM2-135M |
|---|---|---|---|---|---|
| blimp | acc ↑ | 0,537 ± 0,051 | 0,825 ± 0,040 | 0,785 ± 0,046 | 0,804 ± 0,042 |
| code-pairs | acc ↑ | 0,898 ± 0,089 | 0,787 ± 0,160 | 0,823 ± 0,139 | 0,954 ± 0,063 |
| heldout-bpb | bpb ↓ | 0,735 ± 0,113 | 1,078 ± 0,063 | 0,720 ± 0,154 | 0,657 ± 0,120 |
| hellaswag | bpb_correct ↓ | 1,972 ± 0,053 | 0,933 ± 0,017 | 0,953 ± 0,016 | 0,832 ± 0,019 |

Lectura de los datos: el modelo supera a GPT-2 y Pythia-160M en la tarea de pares de código (code-pairs), pero queda por debajo de SmolLM2-135M, que entrenó con mucho más código. En conocimiento lingüístico general (blimp) y en inglés (hellaswag) el rendimiento es claramente inferior al de los tres modelos de referencia, coherente con su entrenamiento exclusivo en código. En bits por byte sobre repositorios Apache reservados obtiene 0,735, frente a 0,858 del modelo de 40M entrenado con la misma receta.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,44 GB solo para pesos (109,5M × 4 bytes), más overhead de activaciones y caché KV; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- Cuantización: no se publican pesos cuantizados, pero al ser safetensors float32 es convertible a GGUF y cuantizable a 8 o 4 bits con herramientas estándar, reduciendo el peso a unos 110 MB o 55 MB respectivamente.
- GPU recomendadas: cualquier GPU moderna sirve; el requisito declarado para vLLM es compute capability 7.0 o superior (Volta en adelante). Una RTX 4090, A100 o H100 están sobradamente dimensionadas; el modelo está pensado para ejecutarse en hardware modesto.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 2 GB de VRAM, e incluso en CPU con llama.cpp u Ollama para uso puntual.
- Opciones de despliegue: transformers (código de ejemplo en la model card), vLLM (`vllm serve ata-systems/trashpanda-110m-apache --max-model-len 512`, solo completions, sin plantilla de chat), y por formato safetensors es compatible con TGI y con conversión a llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. Por tamaño, se espera throughput muy alto y latencia de milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Rendimiento relativo |
|---|---|---|---|---|---|
| trashpanda-110m-apache | 109,5M | 512 | Apache 2.0 | Código ASF (mayoría Java) | Mejor en code-pairs que GPT-2 y Pythia-160M; peor en blimp y hellaswag |
| GPT-2 | 124M (aprox.) | 1.024 | MIT | Texto general web | Mejor en blimp y hellaswag; peor en code-pairs y heldout-bpb |
| EleutherAI/pythia-160m | 160M | 2.048 | Apache 2.0 | Texto general (The Pile) | Mejor en hellaswag y blimp; peor en code-pairs |
| SmolLM2-135M | 135M | 2.048 | Apache 2.0 | Texto y código a gran escala | Mejor en code-pairs, heldout-bpb y hellaswag; peor en blimp |

La comparación muestra el compromiso del modelo: gana en la tarea específica de código frente a modelos generalistas de tamaño similar, pero pierde claramente en conocimiento lingüístico general y en inglés. Frente a SmolLM2-135M, que entrenó con un volumen de código mucho mayor, queda por detrás en la mayoría de métricas de código, lo que el propio autor reconoce.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado para instrucciones ni chat, y no dispone de plantilla de chat. No debe usarse con peticiones en lenguaje natural.
- Alucinación: el autor advierte explícitamente de que inventa hechos. No es fiable para generar información factual.
- Inglés muy limitado: solo ha visto inglés dentro de comentarios de código, por lo que rinde mal en tareas en inglés y, presumiblemente, en cualquier otro idioma.
- Contexto corto: 512 tokens, insuficiente para ficheros grandes o conversaciones multi-turno.
- Sesgos: no se documentan sesgos específicos en la información disponible; el corpus (código ASF) puede arrastrar sesgos de estilo y de las comunidades que contribuyen a esos proyectos.
- Dominio estrecho: mayoritariamente Java; el rendimiento en otros lenguajes (Python aparece en la evaluación de code-pairs) no está caracterizado en profundidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor recuerda que el código de entrenamiento proviene de proyectos ASF y que debe consultarse el fichero NOTICE de cada proyecto para la atribución.
- La procedencia incluida es evidencia, no certificación de derechos sobre los datos ni de calidad del modelo, tal como señala el propio autor.
- Para producción: al ser un modelo de 110M sin ajuste, cualquier uso en atención al cliente o generación abierta requerirá un ajuste previo y validación; no está pensado para ello.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ata-systems/trashpanda-110m-apache
- Repositorio de la herramienta trashpanda: https://github.com/AtA-Systems/trashpanda
- GPT-2 (referencia de comparación): https://huggingface.co/gpt2
- EleutherAI/pythia-160m (referencia de comparación): https://huggingface.co/EleutherAI/pythia-160m
- HuggingFaceTB/SmolLM2-135M (referencia de comparación): https://huggingface.co/HuggingFaceTB/SmolLM2-135M
