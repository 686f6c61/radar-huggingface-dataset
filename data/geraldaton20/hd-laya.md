# geraldaton20/hd-laya

## Resumen

hd-laya es una extension del modelo base laya (convaiinnovations/laya) que elimina el limite de aproximadamente 20 opciones de eleccion del motor original mediante un indice de opciones hiperdimensional (HDC/VSA). Lo desarrolla el usuario geraldaton20 y se distribuye bajo licencia Apache-2.0. El modelo base laya es un motor de decision de tipo "System-1" orientado a la seleccion rapida de intents en tareas de compresion del lenguaje natural.

El problema que aborda es concreto: laya no escala bien cuando el numero de opciones (intents) crece. hd-laya inserta un indice SimHash que reduce el espacio de K opciones a 20 candidatas antes de pasar la decision al motor laya, que permanece sin modificar. En los benchmarks publicados, esta reduccion produce mejoras de hasta +32 puntos porcentuales en CLINC150 (151 intents) y +20 puntos en BANKING77 (77 intents), mientras que en datasets con 10 o 20 intents el rendimiento se mantiene identico.

La relevancia actual radica en que demuestra que un enfoque neuro-simbolico ligero (HDC/VSA sobre un motor de decision existente) puede resolver el cuello de botella de escalabilidad en clasificacion de intents sin reentrenar el modelo base. El repositorio ocupa 0,5 GB e incluye pesos entrenados opcionales, una exportacion ONNX y resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida neuro-simbolica: indice HDC (SimHash/VSA) + motor de decision System-1 laya |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos .pt y exportacion ONNX) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt), ONNX (.onnx) |

## Arquitectura y entrenamiento

La arquitectura sigue el flujo `Estado → indice HDC (SimHash, reduce K a 20) → laya base → eleccion`. El componente HDC/VSA actua como un filtro de candidatos: dado un estado de entrada, calcula representaciones hiperdimensionales y selecciona las 20 opciones mas probables mediante SimHash, que luego el motor laya evalua con su mecanica System-1 sin modificaciones. Esta separacion permite escalar a cientos de opciones manteniendo el coste de decision del motor base.

El autor publica dos cabezas entrenadas opcionales: `hd_laya_trained.pt` (entrenada en Kaggle v4, K=20, con un delta de +3,1 puntos) y `hd_laya_trained_calibrated.pt` (misma cabeza con temperatura de calibracion 1.427). Segun la model card, estas cabezas entrenadas rinden peor que la variante SimHash en CLINC150, por lo que la recomendacion de produccion es usar la combinacion de laya base con SimHash HDC. No se detalla el volumen de datos de entrenamiento ni la composicion del dataset.

## Capacidades

- Clasificacion y seleccion de intents en ingles mediante decision System-1.
- Escalado a espacios de opciones grandes (77 y 151 intents evaluados) gracias al indice HDC.
- Indexacion de opciones con SimHash para reducir el espacio de busqueda a un subconjunto de 20 candidatas.
- Integracion como capa sobre el motor laya sin alterar su funcionamiento interno.
- Exportacion a ONNX para despliegue en entornos no PyTorch.
- Calibracion de temperatura opcional sobre la cabeza entrenada.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificacion de intents en asistentes conversacionales: el indice HDC reduce cientos de intents a 20 candidatas antes de la decision, lo que permite manejar taxonomias grandes sin degradar la latencia del motor System-1.
- Enrutamiento de tickets de soporte: con datasets como BANKING77 (77 categorias), hd-laya mejora la precision del 4,0% al 24,0%, lo que lo hace util para derivar consultas bancarias a la cola correcta.
- Deteccion de comandos en interfaces de voz o texto: en SNIPS y ATIS mantiene la precision del modelo base (63,5% y 84,5%) con solo 10 y 20 intents, por lo que sirve para dominios acotados donde no se necesita escalado.
- Prototipado rapido de clasificadores de dominio: la exportacion ONNX (0,7 MB de grafo mas 100 MB de datos) permite desplegar el indice en entornos de inferencia ligeros.
- Investigacion en sistemas neuro-simbolicos: sirve como banco de pruebas para comparar cabezas entrenadas frente a indexacion SimHash en tareas de decision.
- Clasificacion multietiqueta de conversaciones: al mantener el motor laya intacto, se puede reutilizar en pipelines existentes que ya integren laya y solo necesiten ampliar el catalogo de opciones.
- Evaluacion de calibracion: la cabeza calibrada (temp=1.427) permite estudiar el efecto de la temperatura en la seleccion de candidatas.

## Benchmarks y rendimiento

| Dataset | Intents | laya base | hd-laya | Delta | Index recall@20 |
|---|---|---|---|---|---|
| BANKING77 | 77 | 4,0% | 24,0% | +20,0% | ~1,0 |
| CLINC150 | 151 | 20,0% | 52,0% | +32,0% | 0,53 |
| SNIPS | 10 | 63,5% | 63,5% | 0,0 | N/A |
| ATIS | 20 | 84,5% | 84,5% | 0,0 | N/A |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,5 GB y la cabeza entrenada 106 MB, por lo que el modelo cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA; el ejemplo de la model card usa `device="cuda"` sin especificar modelo. Una RTX 3060 o superior es suficiente por el tamano del artefacto.
- Cabe en GPU consumer: si, dado el tamano reducido del repositorio y de los pesos.
- Opciones de despliegue: PyTorch con la libreria `laya`, exportacion ONNX para entornos de inferencia ligeros. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hd-laya | no disponible | no disponible | HDC + System-1 (laya) | Apache-2.0 | Hugging Face + GitHub |
| laya (base) | no disponible | no disponible | System-1 decision | no disponible | Hugging Face (convaiinnovations/laya) |
| Clasificadores Transformer de intents (p. ej. BERT fine-tuned) | ~110M (BERT-base) | 512 tokens | Transformer encoder | Apache-2.0 / MIT | Amplia |

La comparacion con clasificadores Transformer genericos es cualitativa: hd-laya no compite en generacion ni en comprension general, sino en seleccion de opciones dentro de un motor de decision. No se dispone de datos de rendimiento de laya base frente a BERT en los mismos datasets dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El modelo esta disenado exclusivamente para seleccion de opciones/intents, no para generacion de texto, codigo ni razonamiento general.
- La cabeza entrenada rinde peor que la variante SimHash en CLINC150, segun reconoce el propio autor; no debe usarse en produccion sin validacion.
- El index recall@20 en CLINC150 es 0,53, lo que implica que el indice HDC descarta la opcion correcta en casi la mitad de los casos; esto limita el techo de precision.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de seleccion erronea de intent cuando el indice falla.
- La licencia Apache-2.0 permite uso comercial, pero requiere atribucion a NandhaKishorM/laya segun la model card.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, y fue creado en noviembre de 2026; no hay evidencia de uso en produccion ni validacion independiente.
- No se documentan sesgos especificos, pero al entrenarse solo en ingles y sobre datasets de dominio acotado (banca, comandos), el rendimiento fuera de esos dominios es incierto.
- La documentacion es escasa: no hay informacion sobre contexto, parametros totales ni composicion del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/geraldaton20/hd-laya
- Repositorio GitHub: https://github.com/sensesVoid/hd-laya
- Upstream laya: https://github.com/NandhaKishorM/laya
- Modelo base: https://huggingface.co/convaiinnovations/laya
