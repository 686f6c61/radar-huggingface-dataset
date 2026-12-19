# Alejo11931/XLMR-Prostata-bs32-QLoRA

## Resumen

XLMR-Prostata-bs32-QLoRA es un adaptador LoRA para reconocimiento de entidades nombradas (NER) en el dominio clinico de prostata, construido sobre el modelo base multilingue FacebookAI/xlm-roberta-large. Lo desarrolla el usuario Alejo11931 y se publica en Hugging Face como un repositorio PEFT de unos 0,1 GB, lo que indica que solo contiene los pesos del adaptador y no el modelo base completo.

El modelo resuelve la extraccion estructurada de informacion clinica en espanol: identifica 21 etiquetas BIO que cubren edad, cancer, biomarcadores, escala de Gleason, estadificacion TNM, cirugia, tratamiento, medicamentos, dosis y fechas. Es relevante porque demuestra un flujo de ajuste fino eficiente en parametros (QLoRA de 4 bits en formato NF4) sobre un encoder grande, con resultados de F1 cercanos a 0,964 en el conjunto de prueba declarado por el autor.

La arquitectura subyacente es un transformer encoder (XLM-RoBERTa large) con una cabeza de clasificacion de tokens, y el adaptador se entrena con rango 16 y longitud maxima de 128 tokens, lo que lo hace adecuado para fragmentos cortos de historia clinica mas que para documentos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con adaptador LoRA y cabeza de token classification |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,1 GB; el modelo base no se incluye en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | QLoRA NF4 de 4 bits para el entrenamiento; los pesos publicados son del adaptador en safetensors |
| Idiomas soportados | Espanol (es) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Pipeline | token-classification |
| Etiquetas | 21 etiquetas BIO |
| Libreria | peft (con bitsandbytes en entrenamiento) |
| Modelo base | FacebookAI/xlm-roberta-large |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa large, un encoder transformer multilingue preentrenado con enmascaramiento de tokens. Sobre el se aplica un adaptador LoRA con rango r=16, alpha=32 y dropout=0,1, y se anade una cabeza de clasificacion de tokens para las 21 etiquetas BIO del esquema clinico. El ajuste se realiza con QLoRA en cuantizacion NF4 de 4 bits, lo que reduce el consumo de memoria frente a un ajuste completo.

El entrenamiento usa batch 32, 10 epocas, semilla 42, learning rate 0,0002, weight decay 0,01 y longitud maxima de 128 tokens. El checkpoint final se selecciona por F1 de validacion. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del corpus, aunque la model card menciona que se conservan las palabras de cuatro anotaciones defectuosas del corpus. No se indica si hubo RLHF, DPO ni tecnicas de decodificacion especulativa, algo que en un modelo encoder de NER no aplica.

## Capacidades

- Extraccion de entidades clinicas en espanol con 21 etiquetas BIO.
- Reconocimiento de edad, cancer, biomarcadores (por ejemplo PSA), escala de Gleason, estadificacion TNM, cirugia, tratamiento, medicamentos, dosis y fechas.
- Clasificacion a nivel de subtoken con alineacion a palabras, segun la model card.
- Procesamiento de fragmentos cortos de texto clinico (hasta 128 tokens).
- No soporta generacion de texto, razonamiento libre, codigo, matematicas ni vision.
- No se documenta soporte de tool calling, function calling ni agentes.
- Capacidad multilingue limitada al espanol en el ajuste, aunque el modelo base sea multilingue.

## Casos de uso

- Extraccion de entidades en informes de anatomia patologica: el modelo identifica Gleason, TNM y biomarcadores en fragmentos de texto de hasta 128 tokens, lo que permite poblar bases de datos estructuradas de tumores de prostata.
- Preprocesado para sistemas de historia clinica electronica: se usa como primer paso para normalizar campos como edad, medicamentos y dosis antes de alimentar un motor de reglas o un sistema de codificacion clinica.
- Anonimizacion asistida: al detectar fechas, edades y entidades clinicas, puede apoyar pipelines de desidentificacion de registros medicos en espanol.
- Investigacion epidemiologica: extraccion masiva de variables (biomarcadores, tratamientos, cirugias) de cohortes de informes clinicos para analisis retrospectivos.
- Busqueda semantica sobre corpus clinicos: las entidades extraidas se indexan para permitir consultas estructuradas sobre pacientes con criterios como PSA o estadio TNM.
- Control de calidad de anotaciones: el modelo puede usarse como preanotador en tareas de etiquetado manual, reduciendo el esfuerzo de revision humana en corpus de prostata.
- Integracion en pipelines de NLP clinico con PEFT: al ser un adaptador ligero de 0,1 GB, se puede cargar sobre una instancia compartida de xlm-roberta-large y cambiar de tarea sin duplicar el modelo base.

## Benchmarks y rendimiento

Resultados de prueba declarados por el autor (metricas seqeval sobre subtokens alineados, excluyendo posiciones -100):

| Metrica | Valor |
|---|---|
| Precision | 0,958753 |
| Recall | 0,969481 |
| F1 | 0,964087 |
| Accuracy | 0,993661 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB, pero la inferencia requiere cargar el modelo base xlm-roberta-large (aproximadamente 560 millones de parametros) junto con el adaptador.
- VRAM estimada: entre 2 y 3 GB en precision FP16 para el modelo base mas el adaptador, y alrededor de 1,5 a 2 GB si se cuantiza el base a 8 o 4 bits.
- Cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien funciona en CPU, aunque con mayor latencia.
- GPU recomendadas para produccion: A10, L4, A100 o H100 si se necesita alto throughput; para lotes pequenos basta una RTX 4090.
- Opciones de despliegue: transformers con peft, vLLM (soporte PEFT), TGI con adaptadores, o exportacion a ONNX; llama.cpp y Ollama no son aplicables porque el modelo es un encoder de clasificacion de tokens, no un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLMR-Prostata-bs32-QLoRA | Adaptador sobre xlm-roberta-large (~560M) | 128 tokens | NER clinico en espanol (21 etiquetas BIO) | No disponible | Hugging Face (39 descargas, 1 like) |
| FacebookAI/xlm-roberta-large | ~560M | 512 tokens | Modelo base multilingue | MIT (segun el modelo original) | Hugging Face |
| Modelos NER clinicos en espanol basados en RoBERTa/BETO | Variable | 512 tokens tipicamente | NER clinico general | Variable | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y disponibilidad.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial; conviene contactar con el autor antes de desplegarlo en produccion.
- El modelo esta ajustado para un dominio muy concreto (prostata) y un esquema fijo de 21 etiquetas BIO; su rendimiento fuera de ese dominio no esta documentado.
- La longitud maxima de 128 tokens obliga a fragmentar documentos clinicos largos, con riesgo de perder contexto en los limites de fragmento.
- Solo se ha evaluado en espanol; aunque el base es multilingue, el adaptador no esta entrenado para otros idiomas.
- Las metricas declaradas (F1 0,964) provienen de un unico conjunto de prueba y no han sido verificadas de forma independiente; el propio autor menciona cuatro anotaciones defectuosas conservadas en el corpus.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y negativos en la extraccion de entidades, especialmente en textos con abreviaturas o formatos atipicos.
- El repositorio tiene muy poca traccion (39 descargas, 1 like) y no se documenta mantenimiento ni soporte.
- No se proporcionan datos sobre sesgos del corpus de entrenamiento ni sobre su procedencia, lo que limita la evaluacion de sesgos clinicos o demograficos.

## Enlaces

- Hugging Face: https://huggingface.co/Alejo11931/XLMR-Prostata-bs32-QLoRA
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
