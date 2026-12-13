# juan1211/lacuna-extrator-qwen2.5-1.5b-lora

## Resumen

Lacuna es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen2.5-1.5B-Instruct, desarrollado por el usuario juan1211 en el contexto del proyecto Lacuna. Su función es extraer información estructurada de extractos de contratos publicados en diarios oficiales municipales de Río de Janeiro y devolver un JSON con campos como tipo de acto, número de contrato, proceso, contratada, CNPJ, objeto, valor y fecha de firma. Resuelve un problema de extracción de información en dominio muy específico: el emparejamiento entre extractos publicados en diarios municipales y los contratos registrados en el portal federal PNCP.

El modelo es relevante porque demuestra que un adaptador pequeño (1.500 millones de parámetros, entrenado en 17,7 minutos sobre una GPU T4 de Colab con 289 ejemplos) puede acercarse a un modelo grande vía API en una tarea de extracción estructurada de dominio cerrado. El proyecto compara explícitamente este adaptador con un extractor por regex y con Claude Opus 5.5 vía API.

La arquitectura subyacente es la del Qwen2.5-1.5B-Instruct (transformer denso, licencia Apache 2.0), y el adaptador se distribuye como pesos PEFT en safetensors. El idioma de trabajo es el portugués (pt) y el caso de uso está acotado a documentos de contratación pública brasileña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-1.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA con r=16 sobre proyecciones de atención y MLP |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenamiento en NF4 (QLoRA) con cálculo en fp16; el adaptador se sirve sobre base en 4 bits o fp32 según el ejemplo de uso |
| Idiomas soportados | Portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer denso de 1.500 millones de parámetros. El entrenamiento emplea QLoRA: el modelo base se cuantiza en NF4 y el cálculo se realiza en fp16. El adaptador LoRA usa r=16, alpha=32 y dropout de 0,05, aplicado a todas las proyecciones de atención y MLP. Se entrenaron 3 épocas con tasa de aprendizaje 2e-4 y scheduler coseno, batch efectivo de 16 y pérdida calculada solo sobre la respuesta. El entrenamiento duró 17,7 minutos en una GPU T4 de Colab y terminó con pérdida de 0,008. Las versiones empleadas fueron torch 2.11, transformers 5.21, peft 0.21.2, trl 1.17.1 y bitsandbytes 0.50.2.

El dataset de entrenamiento consta de 289 fragmentos de extractos de 13 municipios de Río de Janeiro, extraídos de diarios indexados por Querido Diário entre 2025 y 2026: 257 contratos, 19 contrataciones temporales de personal y 13 fragmentos que no son extractos de contrato (términos aditivos, términos de colaboración y similares). Las etiquetas fueron generadas por un LLM (Claude) y revisadas a mano contra el texto; el modelo aprende a imitar esas etiquetas, incluidos los errores que pasaron la revisión. Se excluyeron del entrenamiento 9 fragmentos ambiguos y 2 que coincidían con el conjunto de evaluación. El prompt de sistema es el `LOCAL_PROMPT` del proyecto Lacuna, que combina el prompt del extractor vía API con el esquema JSON del objeto `Ato`.

## Capacidades

- Extracción de información estructurada: convierte un extracto de contrato en un JSON con tipo, número de contrato, proceso, contratada, CNPJ, objeto, valor y fecha de firma.
- Salida adherida a un esquema JSON fijo: con el adaptador, ninguna de las 100 respuestas evaluadas salió fuera del esquema JSON.
- Generación de texto conversacional (heredada del modelo base Qwen2.5-1.5B-Instruct).
- Clasificación implícita del tipo de acto: distingue contratos, contrataciones temporales de personal y fragmentos que no son extractos de contrato.
- Capacidad multilingüe limitada al portugués en el dominio entrenado; el modelo base soporta más idiomas, pero el adaptador no fue entrenado para ellos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Extracción de contratos en diarios oficiales municipales: el modelo lee un fragmento de extracto y devuelve el JSON con los ocho campos del esquema, sustituyendo o complementando un extractor por regex con F1 superior en todos los campos evaluados (por ejemplo, 0,98 en tipo frente a 0,93 del regex).
- Emparejamiento con el PNCP: los JSON generados alimentan el pipeline de Lacuna que busca cada extracto entre los contratos registrados en el portal federal, de modo que el adaptador actúa como primer paso de un flujo de verificación documental.
- Procesamiento masivo de diarios a bajo coste: al ejecutarse sobre una GPU T4 con base en 4 bits, permite procesar lotes de extractos sin coste por token de API, con latencia de 18 s por fragmento (p95 de 28 s).
- Detección de actos que no son contratos: el modelo clasifica términos aditivos, términos de colaboración y otros actos, lo que permite filtrar documentos antes de enviarlos al pipeline de contratos.
- Auditoría y transparencia pública: la extracción estructurada facilita la consulta y el análisis de contrataciones municipales por parte de periodistas, investigadores y organismos de control.
- Comparación de extractores en investigación: sirve como referencia de un modelo pequeño ajustado frente a un extractor por regex y frente a un modelo grande vía API, en el contexto del proyecto Lacuna.
- Extracción de contrataciones temporales de personal: el modelo distingue esta categoría de los contratos, aunque con la advertencia de que los datos de entrenamiento están anonimizados.

## Benchmarks y rendimiento

F1 por campo en el conjunto de evaluación del proyecto Lacuna (60 fragmentos de test con etiquetas revisadas a mano). Objeto y nombre cuentan como acierto con solapamiento de tokens a partir de 0,5 y 0,8, y el valor con redondeo en céntimos.

| Campo | Qwen2.5-1.5B sin ajuste | Este modelo | Regex |
|---|---:|---:|---:|
| tipo | 0,07 | 0,98 | 0,93 |
| número de contrato | 0,07 | 0,93 | 0,78 |
| proceso | 0,04 | 0,97 | 0,82 |
| nombre de la contratada | 0,03 | 0,93 | 0,80 |
| CNPJ de la contratada | 0,12 | 1,00 | 0,86 |
| objeto | 0,07 | 0,97 | 0,95 |
| valor | 0,07 | 0,99 | 0,91 |
| fecha de firma | 0,04 | 0,92 | 0,70 |

Las columnas del modelo se midieron en una T4 de Colab con la base en 4 bits. Sin ajuste, el Qwen devolvió JSON fuera del esquema en 58 de los 60 fragmentos, que cuentan como error. Con el adaptador, ninguna de las 100 respuestas salió fuera del JSON, con latencia de 18 s por fragmento (p95 de 28 s).

En el conjunto de desarrollo (40 fragmentos), el modelo obtuvo F1 de 0,88 en fecha, 0,86 en nombre y 0,91 en número de contrato. Claude Opus 5.5 vía API obtuvo 0,96, 0,91 y 0,89 respectivamente, a un coste de 0,014 USD por documento, medido antes de la anonimización de los datos.

## Requisitos de hardware

- VRAM estimada para inferencia: con base en 4 bits (NF4) el modelo ocupa del orden de 1 GB de pesos más el adaptador LoRA y las activaciones; con base en fp32, como en el ejemplo de la model card, se requieren aproximadamente 6 GB solo para pesos.
- GPU recomendadas: T4 de Colab es suficiente para entrenamiento e inferencia en 4 bits (así se midió); cualquier GPU consumer con 8 GB o más de VRAM puede ejecutar la base en 4 bits.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8 GB de VRAM usando cuantización de 4 bits.
- Opciones de despliegue: transformers + peft (ejemplo oficial de la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 18 s por fragmento en T4 con base en 4 bits, p95 de 28 s; no se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lacuna (este adaptador) | 1.500 M (base) | no disponible | F1 entre 0,92 y 1,00 en los ocho campos | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct sin ajuste | 1.500 M | no disponible | F1 entre 0,03 y 0,12; JSON fuera de esquema en 58/60 | Apache 2.0 | Hugging Face |
| Extractor por regex (Lacuna) | no aplica | no aplica | F1 entre 0,70 y 0,95 | no disponible | Código del proyecto |
| Claude Opus 5.5 vía API | no disponible | no disponible | F1 de 0,96 en fecha, 0,91 en nombre y 0,89 en número (conjunto dev) | propietaria | API de pago (0,014 USD por documento) |

## Limitaciones y advertencias

- Las etiquetas de entrenamiento y el borrador del conjunto de evaluación provienen de Claude; aunque ambos fueron revisados a mano, la comparación puede favorecer a modelos que escriben como Claude.
- Los 13 municipios del entrenamiento son los mismos que los de la evaluación; en diarios con otro formato el rendimiento debe caer.
- Entrenamiento y evaluación usan datos anonimizados: en las contrataciones temporales el nombre se sustituye por `Pessoa XXXXXX`. Con nombre y CPF reales, el modelo puede fallar más en el tipo y el nombre de esos casos.
- Entrenamiento y conjunto de evaluación se separaron por texto y por contrato, no por diario; diez fragmentos del conjunto de evaluación tienen en el entrenamiento un fragmento del mismo diario con cabecera y pie similares.
- El conjunto de test es pequeño: el CNPJ aparece en 10 a 14 fragmentos, y un acierto más o menos cambia mucho el F1.
- El resultado depende del prompt: con otro prompt distinto del `LOCAL_PROMPT` de Lacuna, la salida cambia.
- Un extracto sin par en el PNCP indica que la información no llegó al portal federal, no dice nada sobre la legalidad del contrato.
- El adaptador solo se ha validado para portugués y para el dominio de contratación pública municipal brasileña; no se documenta su comportamiento en otros dominios o idiomas.
- Riesgo de alucinación en campos no presentes en el texto del extracto: no se documenta un mecanismo explícito de abstención.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct mantiene su propia licencia Apache 2.0, que debe respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/juan1211/lacuna-extrator-qwen2.5-1.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del proyecto Lacuna: https://github.com/juan-barross/lacuna
- Notebook de entrenamiento QLoRA: https://github.com/juan-barross/lacuna/blob/main/notebooks/treino_qlora.ipynb
- Dataset de entrenamiento: https://huggingface.co/datasets/juan1211/lacuna-extratos
- Demo en Spaces: https://huggingface.co/spaces/juan1211/lacuna-extrator
- Querido Diário: https://queridodiario.ok.org.br/
