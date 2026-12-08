# coded-by-49/LANGBRIDGE_AI_IGBO_1.0

## Resumen

LangBridge AI Igbo 1.0 es un adaptador PEFT/LoRA para traduccion automatica neuronal ingles-igbo, construido sobre el modelo NLLB-200 distilled 1.3B de Meta AI. Lo desarrolla el usuario coded-by-49 y se distribuye como adaptador (no como modelo completo): es necesario cargar el modelo base `facebook/nllb-200-distilled-1.3B` y adjuntar el adaptador para su uso. El problema que aborda es la escasez de recursos para traduccion de lenguas africanas de bajos recursos, en este caso el igbo, un idioma hablado principalmente en el sureste de Nigeria.

El ajuste se realizo mediante QLoRA con Rank-Stabilized LoRA (RS-LoRA) sobre una version cuantizada a 4 bits del modelo base, con la direccion ingles a igbo (`eng_Latn` a `ibo_Latn`) como unica direccion de entrenamiento. El corpus de ajuste contiene 14.299 pares de frases procedentes de FLORES-101, del benchmark de Ezeani et al. (2020) y de MAFAND-MT, con una longitud maxima de secuencia de 256 tokens durante el entrenamiento.

Es relevante ahora porque la mayoria de modelos de traduccion de alta calidad no cubren adecuadamente lenguas de bajos recursos como el igbo, y este adaptador ofrece un punto de partida ligero (0,2 GB de repositorio) para investigacion y experimentacion en tecnologias de lenguas africanas. Su licencia CC-BY-NC-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (NLLB-200 distilled), adaptador LoRA sobre modelo base |
| Parametros totales | Aproximadamente 1,3 mil millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens maximos de origen y destino durante el entrenamiento (no se especifica limite de inferencia distinto) |
| Tipos de cuantizacion | Base cargado en 4 bits para entrenamiento k-bit; no se detallan otras cuantizaciones del adaptador |
| Idiomas soportados | Ingles (`eng_Latn`) e igbo (`ibo_Latn`) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | safetensors (adaptador PEFT); tokenizer incluido en el repositorio |
| Metodo de adaptacion | QLoRA con Rank-Stabilized LoRA (RS-LoRA) |
| Framework | Hugging Face PEFT |
| Direccion de traduccion entrenada | Ingles a igbo |
| Tamano del repositorio | 0,2 GB |
| Dataset de entrenamiento | coded-by-49/langbridge_ai_v3_igbo_datasets (12.009 train / 1.693 validacion / 597 test) |

## Arquitectura y entrenamiento

El modelo base es NLLB-200 distilled 1.3B, un transformer encoder-decoder de traduccion multilingue desarrollado por Meta AI. Sobre el se aplico un adaptador LoRA con inicializacion RS-LoRA, tras cuantizar el modelo base a 4 bits para el entrenamiento k-bit. El adaptador se entrena unicamente en la direccion ingles a igbo; la direccion inversa fue evaluada de forma exploratoria pero no forma parte del entrenamiento.

Los datos de entrenamiento provienen del dataset LangBridge AI v3, con 12.009 pares para entrenamiento, 1.693 para validacion y 597 para test. Las fuentes son FLORES-101 (material enciclopedico de Wikipedia con traduccion profesional), el benchmark de Ezeani et al. (2020) (dominio de noticias con traduccion humana) y MAFAND-MT (noticias africanas multilingues de Masakhane). Se eliminaron duplicados entre fuentes. La validacion se ejecuta cada 167 pasos de entrenamiento, seleccionando el checkpoint con menor `eval_loss` y con early stopping de paciencia siete comprobaciones de evaluacion. El script de entrenamiento no carga el split de test, que se reserva para la evaluacion final. La model card advierte que no se ha realizado una auditoria exhaustiva frase por frase contra todos los corpus de preentrenamiento de NLLB, por lo que la separacion del test respecto al ajuste de LangBridge esta documentada, pero no se certifica ausencia total de solapamiento con datos de preentrenamiento del modelo base.

## Capacidades

- Traduccion automatica neuronal de ingles a igbo, direccion principal de entrenamiento.
- Traduccion inversa igbo a ingles de caracter exploratorio (evaluada pero no entrenada explicitamente).
- Traduccion de frases cortas y parrafos de hasta 256 tokens.
- Manejo de registro de noticias y material enciclopedico, por la composicion del corpus de entrenamiento.
- Capacidad multilingue heredada del modelo base NLLB-200, aunque el adaptador esta especializado en el par ingles-igbo.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio.

## Casos de uso

- Traduccion de borrador de articulos de noticias: el modelo se entrena parcialmente con corpus de noticias (Ezeani et al. y MAFAND-MT), por lo que es adecuado para generar primeras versiones de traduccion de textos periodisticos que despues revisa un hablante nativo.
- Localizacion de contenido enciclopedico: la inclusion de FLORES-101 permite traducir fragmentos de Wikipedia y material divulgativo del ingles al igbo como paso previo a la revision editorial.
- Investigacion en tecnologias de lenguas de bajos recursos: sirve como punto de partida reproducible para estudiar tecnicas QLoRA y RS-LoRA aplicadas a traduccion de lenguas africanas.
- Desarrollo de herramientas educativas: util para demostraciones docentes de traduccion automatica y para construir prototipos de aprendizaje de igbo para angloparlantes.
- Generacion de datos sinteticos de entrenamiento: las traducciones del adaptador pueden emplearse, con revision humana, para ampliar corpus paralelos ingles-igbo en proyectos de investigacion.
- Evaluacion comparativa de adaptadores: al ser un adaptador ligero (0,2 GB) sobre un modelo base conocido, es util para comparar estrategias de ajuste eficiente en parametros frente a otros adaptadores del mismo modelo base.
- Filtrado y preanotacion en pipelines de datos: puede preanotar pares bilingues para su posterior validacion por traductores, acelerando la construccion de corpus paralelos.

## Benchmarks y rendimiento

La model card menciona una puntuacion AfriCOMET en los resultados de test finales, pero el fragmento de informacion disponible se interrumpe antes de mostrar los valores numericos. No se dispone de cifras concretas de AfriCOMET, BLEU, chrF ni de otros benchmarks en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,3 mil millones de parametros en precision fp16 requiere aproximadamente 2,6 GB solo para pesos; en carga a 4 bits (como en el entrenamiento) baja a alrededor de 0,7-1 GB, mas overhead de activaciones y del adaptador.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia poder ejecutar el modelo en 4 u 8 bits; una RTX 3060, RTX 4060 o superior es suficiente. Para fp16 completo, se recomienda al menos 6-8 GB.
- Cabe en GPU consumer: si, en la mayoria de GPU consumer modernas con cuantizacion.
- Opciones de despliegue: transformers con PEFT (carga del modelo base y del adaptador), y potencialmente llama.cpp u Ollama si se convierte el modelo fusionado a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LangBridge AI Igbo 1.0 | 1,3B (base) + adaptador | 256 tokens (entrenamiento) | CC-BY-NC-4.0 | Hugging Face (adaptador PEFT) | Especializado en ingles-igbo, requiere modelo base |
| facebook/nllb-200-distilled-1.3B | 1,3B | 512 tokens (tipico en NLLB) | CC-BY-NC-4.0 | Hugging Face | Modelo base multilingue, cobertura generica del igbo |
| facebook/nllb-200-3.3B | 3,3B | 512 tokens (tipico en NLLB) | CC-BY-NC-4.0 | Hugging Face | Mayor capacidad multilingue, mas coste de inferencia |
| Modelos NLLB-200 de 600M | 600M | 512 tokens (tipico en NLLB) | CC-BY-NC-4.0 | Hugging Face | Alternativa mas ligera, menor calidad esperada |

No se dispone de datos de rendimiento comparativo (AfriCOMET u otras metricas) en la informacion proporcionada para establecer una comparacion cuantitativa con estos modelos.

## Limitaciones y advertencias

- El adaptador solo fue entrenado en la direccion ingles a igbo; la traduccion igbo a ingles es exploratoria y no debe considerarse validada.
- La licencia CC-BY-NC-4.0 prohibe el uso comercial del modelo y de sus derivados.
- El modelo no debe usarse como unica fuente de verdad en contextos medicos, legales, financieros, de seguridad o contenido oficial; requiere revision por hablantes fluidos de igbo.
- Riesgo de alucinacion y de traducciones inexactas, especialmente en frases largas o dominios alejados de noticias y enciclopedias.
- La longitud maxima de secuencia durante el entrenamiento es de 256 tokens, lo que limita el rendimiento en documentos largos.
- Posible solapamiento no auditado entre el split de test y los datos de preentrenamiento de NLLB; las metricas de test deben interpretarse con cautela.
- Sesgos heredados del modelo base NLLB y de los corpus de entrenamiento (predominio de registro periodistico y enciclopedico).
- El repositorio contiene solo el adaptador; es imprescindible cargar el modelo base, lo que anade dependencia y complejidad de despliegue.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coded-by-49/LANGBRIDGE_AI_IGBO_1.0
- Modelo base: https://huggingface.co/facebook/nllb-200-distilled-1.3B
- Dataset de entrenamiento: https://huggingface.co/datasets/coded-by-49/langbridge_ai_v3_igbo_datasets
- Paper de NLLB-200 (arxiv:2207.04672): https://arxiv.org/abs/2207.04672
- Paper de Ezeani et al. (arxiv:2004.00648): https://arxiv.org/abs/2004.00648
