# lwagari/saiko-lstm-model

## Resumen

Saiko-Trilingual-LSTM es un sistema de traducción automática neuronal (NMT) construido desde cero en PyTorch para la combinación de idiomas afaan oromoo, amárico e inglés. Lo desarrolla lwagari como parte de una tesis de máster en la Universidad de Jimma, y no emplea pesos preentrenados: la arquitectura, el tokenizador y el vocabulario se entrenaron íntegramente con datos propios. El modelo resuelve la traducción entre tres idiomas en seis direcciones distintas con un único checkpoint, algo poco habitual en sistemas seq2seq de este tamaño.

La arquitectura es un encoder-decoder clásico: encoder LSTM bidireccional de 2 capas con 256 dimensiones ocultas, atención de Bahdanau aditiva y decoder LSTM unidireccional de 2 capas. El vocabulario es de 50.004 palabras con tokenizador personalizado y la capa de salida es una proyección lineal con softmax sobre esas 50.004 clases. El checkpoint ocupa aproximadamente 326 MB, aunque el repositorio completo asciende a 160 GB, presumiblemente por artefactos de entrenamiento y datos.

Es relevante por su enfoque de bajo recurso: cubre dos idiomas africanos con escasa representación en los sistemas NMT comerciales (oromoo, con más de 8,3 millones de hablantes, y amárico, con más de 32 millones) y lo hace con licencia MIT, lo que facilita su reutilización y estudio. No obstante, se trata de un modelo académico sin benchmarks publicados y con un pipeline de Hugging Face no declarado, por lo que su uso en producción requiere validación adicional.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2Seq LSTM con atención de Bahdanau |
| Parametros totales | no disponible (checkpoint de ~326 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (LSTM, sin ventana fija documentada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Afaan oromoo (om), amárico (am), inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) y vocabulario en pickle (.pkl) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma seq2seq con atención. El encoder es un LSTM bidireccional de 2 capas con dimensión oculta de 256, que procesa la secuencia de entrada en ambas direcciones; la atención de Bahdanau (aditiva) permite al decoder ponderar los estados ocultos del encoder en cada paso de generación. El decoder es un LSTM unidireccional de 2 capas con dropout de 0,1 y una capa de salida lineal con softmax sobre 50.004 clases. El vocabulario se construyó desde cero con un tokenizador propio.

El entrenamiento se realizó sobre 1.706.118 pares trilingües, con una estrategia de síntesis de datos basada en pivote por inglés y sobremuestreo de más de 1.000 frases conversacionales. Se usó el optimizador Adam con tasa de aprendizaje 0,001, tamaño de lote 64 y entropía cruzada ignorando los tokens de relleno. Entre las técnicas aplicadas destacan la inversión de secuencias de Sutskever, teacher forcing al 50 % y recorte de gradiente a 1,0. El entrenamiento se ejecutó en GPUs Kaggle T4 doble y P100. No se documenta el número total de tokens ni el uso de RLHF o DPO, algo esperable en un modelo de esta naturaleza.

## Capacidades

- Traducción automática en seis direcciones con un único modelo: oromoo ↔ amárico, oromoo ↔ inglés y amárico ↔ inglés.
- Generación de texto secuencia a secuencia a nivel de frase, sin modo de razonamiento ni capacidades de agente.
- Manejo de vocabulario de 50.004 palabras construido específicamente para los tres idiomas.
- Soporte de frases conversacionales gracias al sobremuestreo de más de 1.000 expresiones de ese tipo durante el entrenamiento.
- No dispone de tool calling ni function calling.
- No dispone de capacidades multimodales (visión, audio) ni de decodificación especulativa.
- Capacidad multilingüe limitada a los tres idiomas declarados; no se documentan otros.

## Casos de uso

- Traducción de documentación administrativa entre oromoo y amárico: el modelo puede traducir comunicados y formularios oficiales en Etiopía, donde ambos idiomas conviven, usando la dirección oromoo → amárico con el checkpoint único.
- Localización de contenido web al oromoo: para medios digitales o ONG que publican en inglés y necesitan versiones en oromoo, el modelo permite traducir artículos frase a frase mediante su API de PyTorch.
- Atención al ciudadano en servicios públicos: integrado en un chatbot de ventanilla, puede traducir consultas en amárico a oromoo (o viceversa) para agentes que solo dominan uno de los dos idiomas.
- Investigación lingüística comparada: al ser entrenado desde cero con un vocabulario propio, sirve como línea base reproducible para estudiar el comportamiento de arquitecturas LSTM con atención en lenguas de bajos recursos.
- Docencia y formación de traductores: permite generar borradores de traducción que el profesional revisa, útil en un contexto donde las herramientas comerciales apenas cubren oromoo.
- Traducción de material educativo: escuelas y universidades pueden convertir apuntes y guías entre inglés y amárico para ampliar el acceso a materiales en ambos idiomas.
- Prototipado de sistemas NMT de bajo coste: al ocupar ~326 MB y ejecutarse en CPU o GPU modesta, es adecuado para experimentar con pipelines de traducción en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB para el checkpoint de ~326 MB en FP32; no se documentan cuantizaciones que reduzcan más el consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el propio autor entrenó en Kaggle T4 doble y P100, por lo que una T4 es suficiente para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores; también puede ejecutarse en CPU.
- Opciones de despliegue: PyTorch nativo (carga con `torch.load` y las clases definidas en el repositorio de GitHub), y un `streamlit_app.py` de ejemplo para demo interactiva. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un transformer con pesos en safetensors/GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saiko-Trilingual-LSTM | Seq2Seq LSTM + Bahdanau | om, am, en | no disponible | MIT | Hugging Face + GitHub |
| NLLB-200 (Meta) | Transformer denso | 200 idiomas, incluye om y am | 512 tokens | CC-BY-NC 4.0 | Hugging Face |
| M2M-100 (Meta) | Transformer denso | 100 idiomas, incluye am | 1024 tokens | MIT | Hugging Face |
| Helsinki-NLP opus-mt | Transformer | pares específicos, cobertura limitada de om/am | 512 tokens | CC-BY 4.0 | Hugging Face |

Frente a NLLB-200 y M2M-100, el modelo de lwagari es mucho más pequeño y ligero, pero carece de benchmarks publicados y de la cobertura multilingüe de los sistemas de Meta. Su ventaja principal es la licencia MIT y el enfoque específico en oromoo, un idioma que los modelos multilingües grandes cubren de forma desigual.

## Limitaciones y advertencias

- No se han publicado métricas BLEU, chrF ni evaluaciones humanas, por lo que la calidad real de traducción es desconocida.
- El pipeline de Hugging Face no está declarado, lo que dificulta el uso con `transformers`; requiere cargar las clases personalizadas desde el repositorio de GitHub.
- El repositorio ocupa 160 GB, probablemente por artefactos de entrenamiento, lo que complica la descarga y el almacenamiento.
- Al ser un modelo LSTM sin ventana de contexto documentada, es previsible que tenga dificultades con secuencias largas y párrafos extensos.
- Riesgo de alucinación y de traducciones literales en frases fuera del dominio conversacional cubierto por el sobremuestreo.
- Sesgos potenciales derivados del corpus de entrenamiento, no auditados ni documentados.
- La licencia MIT permite uso comercial, pero la ausencia de evaluación hace recomendable validar el modelo en el dominio concreto antes de desplegarlo.
- No soporta tool calling, agentes ni multimodalidad, por lo que no es adecuado para pipelines agénticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lwagari/saiko-lstm-model
- Repositorio de GitHub con las clases del modelo y `streamlit_app.py`: no disponible en la información proporcionada
- Paper o tesis asociada: no disponible en la información proporcionada
