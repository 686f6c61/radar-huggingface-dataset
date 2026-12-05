# fylypredkin/Qwen3-4B-SimpleText-Sentence

## Resumen

Qwen3-4B-SimpleText-Sentence es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-4B, desarrollado por el usuario fylypredkin en el marco del proyecto universitario SPJ-SimpleText, vinculado a la tarea CLEF SimpleText 2026. No es un modelo independiente, sino un conjunto de pesos de adaptador que especializa el modelo base en la simplificacion de frases de texto biomedico en ingles, transformando fragmentos de literatura cientifica en lenguaje llano.

El adaptador se entrena con QLoRA sobre el corpus Cochrane-auto, un conjunto de textos cientificos biomedicos con sus correspondientes versiones en lenguaje sencillo. El objetivo es reducir la complejidad lexica y sintactica de frases tecnicas manteniendo la fidelidad del contenido, una tarea relevante para divulgacion medica, accesibilidad y sistemas de apoyo a pacientes.

El modelo hereda la arquitectura transformer densa de Qwen3-4B (4 mil millones de parametros), pero el adaptador anade solo un pequeno conjunto de pesos entrenables con rango LoRA 8. Su relevancia actual radica en demostrar la viabilidad de especializar modelos pequenos de proposito general para tareas de simplificacion biomedica con recursos limitados de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4 mil millones (modelo base); adaptador LoRA con rango 8 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (limite de entrada en entrenamiento: 512 tokens; limite de salida: 128 tokens) |
| Tipos de cuantizacion | QLoRA durante entrenamiento (cuantizacion del modelo base); opciones de cuantizacion para inferencia no especificadas |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (sujeta a la licencia del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer denso de 4 mil millones de parametros. El ajuste fino se realizo con QLoRA, es decir, cuantizando el modelo base y entrenando unicamente los pesos de adaptadores de bajo rango insertados en las capas. La configuracion LoRA emplea rango 8, alpha 16 y dropout 0.05, con un limite de 512 tokens de entrada y 128 de salida.

El entrenamiento utilizo el corpus Cochrane-auto de textos cientificos biomedicos y sus versiones en lenguaje llano, con 11.510 muestras de entrenamiento, 1.697 de validacion y 1.512 de test. Se configuraron 3 epocas, tasa de aprendizaje 5e-05, tamano de lote 1 con acumulacion de gradiente 4 (lote efectivo 4) y semilla 42. El checkpoint seleccionado corresponde al paso 8.634, elegido por perdida de validacion. No se menciona el uso de RLHF ni DPO; el ajuste es supervisado sobre pares de texto complejo y simplificado.

## Capacidades

- Simplificacion de frases biomedicas en ingles: transforma oraciones tecnicas de literatura cientifica en lenguaje llano.
- Generacion de texto condicionada a una instruccion con formato de prompt especifico del proyecto.
- Reduccion de complejidad lexica y sintactica a nivel de frase (no de documento completo).
- Capacidad conversacional heredada del modelo base Qwen3-4B (pipeline text-generation, tag conversational).
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en el adaptador.

## Casos de uso

- Divulgacion medica: simplificar frases de resumenes de revisiones Cochrane para que pacientes y publico general comprendan los hallazgos, aprovechando el entrenamiento especifico sobre ese corpus.
- Accesibilidad de contenidos sanitarios: adaptar fragmentos de guias clinicas o prospectos a un lenguaje mas claro para personas con baja alfabetizacion en salud.
- Apoyo a la redaccion cientifica: generar borradores en lenguaje llano de abstracts biomedicos que luego un profesional revisa y ajusta.
- Investigacion en procesacion de lenguaje natural: servir como linea base reproducible en la tarea CLEF SimpleText 2026 para comparar tecnicas de simplificacion.
- Sistemas de informacion al paciente: integrar el adaptador en un pipeline que reciba una frase tecnica y devuelva una version simplificada, con verificacion humana posterior.
- Docencia y formacion: usar el modelo como ejemplo practico de ajuste fino con QLoRA sobre un dominio especializado con recursos limitados.

## Benchmarks y rendimiento

Resultados en el split de test reservado del proyecto, en escala 0-100 segun la implementacion de evaluacion del proyecto:

| Metrica | Puntuacion |
|---|---:|
| SARI | 15.44 |
| BLEU | 23.03 |
| BERTScore F1 | 57.14 |

No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 4 mil millones de parametros en precision completa requiere aproximadamente 8 GB solo para pesos, mas overhead de activaciones y contexto; con cuantizacion de 4 bits puede situarse en torno a 3-4 GB.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia comoda en precision alta; el script interactivo del proyecto requiere una GPU CUDA.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM segun cuantizacion (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: el proyecto proporciona un script interactivo (`interactive.py`) que carga el adaptador sobre el modelo base; tambien es posible usar PEFT con transformers, y opciones como vLLM, llama.cpp u Ollama requeririan convertir o fusionar el adaptador con el modelo base (no documentado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SimpleText-Sentence | 4B (base) + LoRA | no disponible | Simplificacion biomedica (adaptador) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4B | no disponible | Proposito general | Apache 2.0 | Hugging Face |
| Alternativas de simplificacion biomedica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables de simplificacion biomedica en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador puede copiar la entrada de forma literal sin simplificarla.
- Puede fallar al eliminar frases innecesarias, segun reconoce el autor.
- El texto generado puede conservar terminologia compleja o contener imprecisiones factuales.
- La evaluacion a nivel de frase incluye referencias y predicciones vacias, lo que afecta a la interpretacion de las metricas.
- Disenado para investigacion y educacion; las salidas requieren verificacion humana y no constituyen consejo medico.
- Solo soporta ingles; no se documenta cobertura multilingue.
- El uso y la redistribucion estan sujetos a la licencia del modelo base Qwen3-4B y sus terminos asociados.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere escasa validacion externa.
- El tamano del repositorio es 0.0 GB, lo que puede indicar que los pesos del adaptador no estan subidos o son muy pequenos; conviene verificar la integridad antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/fylypredkin/Qwen3-4B-SimpleText-Sentence
- Repositorio del proyecto: https://github.com/ubejtemena/SPJ-SimpleText
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
