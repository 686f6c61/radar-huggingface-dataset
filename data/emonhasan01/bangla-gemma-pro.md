# emonHasan01/bangla-gemma-pro

## Resumen

Bangla-Gemma-Pro es un ajuste fino mediante QLoRA del modelo base Qwen/Qwen3.5-0.8B, publicado por el desarrollador independiente emonHasan01 en Hugging Face. A pesar del nombre, no deriva de la familia Gemma: se trata de un adaptador PEFT sobre la torre de texto de un transformer de 0,87 mil millones de parametros, entrenado con el conjunto de datos Bangla-Instruct para generacion de texto en bengali e ingles.

Su relevancia no reside en el rendimiento, sino en su caracter documentado de resultado negativo. El propio autor advierte en la model card que el ajuste no produjo generacion utilizable en bengali: las respuestas son gramaticalmente incorrectas, inventan hechos y los benchmarks se situan en el nivel del azar. Se publica como registro metodologico de lo que se intento, como se midio y por que no funciono, no como un modelo para desplegar.

El modelo resulta util, por tanto, como caso de estudio sobre los limites del ajuste fino en modelos de menos de mil millones de parametros cuando el idioma objetivo esta poco representado en los datos de preentrenamiento, y como referencia para disenar evaluaciones mas adecuadas en escenarios de bajo recursos linguisticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), adaptadores LoRA sobre la torre de texto |
| Parametros totales | 873.438.784 (base: 865.765.440; adaptadores entrenables: 12.779.520, 1,48 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ventana de entrenamiento filtrada a 512 tokens) |
| Tipos de cuantizacion | Base en 4 bits NF4 durante el entrenamiento; no se documentan otras cuantizaciones publicadas |
| Idiomas soportados | Bengali (bn) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA sobre Qwen/Qwen3.5-0.8B, un transformer decoder-only de 865.765.440 parametros. El entrenamiento se realizo con Unsloth, con la base cuantizada en 4 bits NF4 y adaptadores de rango 32, alpha 64 y dropout 0 sobre los modulos q, k, v, o, gate, up y down. Se entrenaron 12.779.520 parametros, un 1,48 % del total.

El conjunto de datos fue md-nishat-008/Bangla-Instruct, con 342.391 pares y una longitud mediana de 729 tokens. El filtrado a una ventana de 512 tokens descarto el 97 % de los ejemplos y dejo 10.700; 400 pasos con un tamano de lote efectivo de 16 vieron aproximadamente 6.400 de ellos. Ademas, la plantilla de chat de Qwen3.5 inyectaba un par vacio de etiquetas think en cada turno del asistente, de modo que los 10.700 ejemplos ensenaron al modelo a emitir un bloque de razonamiento vacio antes de responder. El entrenamiento se ejecuto en fp32 porque Unsloth no pudo usar la ruta fp16 en esta arquitectura.

## Capacidades

- Generacion de texto conversacional en bengali e ingles, con calidad no fiable segun el propio autor.
- Ajuste para instrucciones mediante QLoRA sobre un modelo base ya alineado.
- Soporte de plantilla de chat de Qwen3.5, con su par de etiquetas think (que en este ajuste se emitia vacio).
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio.
- Capacidad multilingue limitada a los dos idiomas declarados; el rendimiento real en bengali esta por debajo del umbral de utilidad.

## Casos de uso

- Estudio de resultados negativos en ajuste fino: sirve como referencia documentada de como un QLoRA sobre un modelo de 0,8B no instala competencia linguistica en un idioma poco cubierto, con datos concretos de configuracion y evaluacion.
- Diseno de pipelines de evaluacion para lenguas de bajos recursos: el autor documenta que tres de cinco benchmarks bengali no cargaron y que la perplejidad no se midio, lo que ilustra los fallos tipicos de los arneses de evaluacion.
- Analisis del impacto de la plantilla de chat: permite reproducir como la inyeccion de etiquetas think vacias degrada el aprendizaje en ajustes con Qwen3.5.
- Docencia sobre filtrado de datos: el caso del descarte del 97 % de los ejemplos por una ventana de 512 tokens es un ejemplo practico de como el tokenizado del bengali penaliza ventanas dimensionadas para ingles.
- Comparacion de estrategias de cuantizacion: el registro de la caida a fp32 por incompatibilidad de Unsloth con fp16 en qwen3_5 es util para planificar entrenamientos con restricciones de memoria.
- Referencia para decidir escalar de tamano: el propio autor recomienda usar modelos mayores para generacion en bengali, lo que convierte esta ficha en un punto de partida para justificar esa decision.

## Benchmarks y rendimiento

| Benchmark | Opciones | Azar | Qwen3.5-0.8B | Este modelo | Delta |
|---|---|---|---|---|---|
| bangla-mmlu | 4 | 0,250 | 0,283 | 0,240 | -0,043 |
| piqa-bn | 2 | 0,500 | 0,500 | 0,530 | +0,030 |
| Media | | | 0,392 | 0,385 | -0,007 |

Tres benchmarks planificados no cargaron: hishab/commonsenseqa-bn, hishab/openbookqa-bn e hishab/boolq_bn. La perplejidad no se midio porque csebuetnlp/xlsum es un dataset basado en scripts y las versiones recientes de datasets ya no los ejecutan. El autor senala que la columna del azar es la clave de la tabla: ambos modelos estan en el suelo y la diferencia media de -0,007 no aporta informacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 1,8 GB en el repositorio; con la base en 4 bits el conjunto cabe en torno a 1-2 GB, y en fp16 alrededor de 2 GB solo para los pesos del modelo base.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para la base cuantizada; para fp16 se recomienda al menos 4-6 GB.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: PEFT con transformers para cargar el adaptador sobre la base; llama.cpp u Ollama si se fusionan y convierten los pesos; vLLM y TGI para servir la base con adaptadores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bengali | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bangla-Gemma-Pro | 873 M (12,8 M entrenables) | no disponible | Rendimiento a nivel de azar | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 865 M | no disponible | Debil, respuestas corruptas | Apache 2.0 | Hugging Face |
| TituLLM | Orden de magnitud mayor (segun la model card) | no disponible | Evaluado con benchmarks bengali | no disponible | no disponible |

El autor menciona TituLLM como referencia de evaluacion, pero no aporta sus cifras ni su licencia; la comparativa con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste no produce generacion bengali utilizable: texto fluido en apariencia pero agramatical y con hechos inventados.
- En la pregunta de prueba sobre Rabindranath Tagore, cuatro configuraciones de decodificacion generaron cuatro anos de fallecimiento falsos distintos, ninguno el correcto (1941).
- La decodificacion greedy entra en bucles de repeticion; las penalizaciones sustituyen el bucle por pseudopalabras.
- Los benchmarks se situan en el nivel del azar, por lo que no discriminan entre este modelo y su base.
- La plantilla de chat inyecta bloques de razonamiento vacios, lo que puede degradar cualquier uso conversacional.
- El 97 % de los datos de entrenamiento se descarto por una ventana de 512 tokens inadecuada para bengali.
- El entrenamiento en fp32 reduce el beneficio esperado de la cuantizacion 4-bit.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explicitamente el despliegue.
- Riesgo alto de alucinacion factual y de sesgos derivados de los datos de instrucciones no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emonHasan01/bangla-gemma-pro
- Perfil del autor en Hugging Face: https://huggingface.co/emonHasan01
- GitHub del autor: https://github.com/Md-Emon-Hasan
- LinkedIn del autor: https://www.linkedin.com/in/md-emon-hasan-695483237/
- WhatsApp del autor: https://wa.me/8801834363533
- Portfolio: https://emonlabs-ai.hitechparks.com/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/md-nishat-008/Bangla-Instruct
