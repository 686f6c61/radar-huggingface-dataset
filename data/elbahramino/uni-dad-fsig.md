# elbahramino/uni-DAD-FSIG

## Resumen

Uni-DAD (Unified Distillation and Adaptation of Diffusion Models) es un conjunto de pesos entrenados para generacion de imagenes few-shot, es decir, adaptar un modelo de difusion a un dominio objetivo nuevo disponiendo de tan solo 10 imagenes de ejemplo. Lo desarrollan Yara Bahram, Melodie Desbos, Mohammadhadi Shateri y Eric Granger, y el trabajo ha sido aceptado en CVPR 2026 (arXiv 2511.18281). El repositorio de Hugging Face, publicado por el usuario elbahramino, contiene los checkpoints resultantes del metodo, no un modelo base generico.

El modelo combina destilacion (para reducir el numero de pasos de muestreo) y adaptacion de dominio en un unico marco, lo que permite generar imagenes del dominio objetivo en pocos pasos y con muy pocos datos. Se publican variantes para cuatro dominios: Babies, Sunglasses, MetFaces y Cats, cada una con y sin "target teacher" (una variante que incorpora un profesor especifico del dominio objetivo durante la destilacion). El repositorio ocupa 17,7 GB y los pesos estan en formato PyTorch (`pytorch_model.bin`).

Su relevancia radica en que aborda un problema practico de la generacion de imagenes: adaptar modelos de difusion a dominios con datos escasos sin reentrenar desde cero y manteniendo calidad visual razonable, con metricas FID e Intra-LPIPS reportadas para cada configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (destilado y adaptado a dominio); arquitectura base concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (generacion de imagenes, sin componente textual documentado) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`pytorch_model.bin`) |

## Arquitectura y entrenamiento

Uni-DAD propone un marco unificado de destilacion y adaptacion de modelos de difusion para generacion de imagenes few-shot en pocos pasos. El metodo parte de un modelo de difusion preentrenado y lo adapta a un dominio objetivo usando solo 10 imagenes de ese dominio, combinando la adaptacion de dominio con la destilacion para reducir los pasos de muestreo. La model card distingue dos configuraciones por dominio: con "target teacher" (se emplea un profesor especifico del dominio objetivo) y sin el.

Los pesos publicados corresponden a cuatro dominios (Babies, Sunglasses, MetFaces y Cats) en regimen de 10-shot. No se detallan en la informacion disponible el numero de tokens o imagenes de entrenamiento del modelo base, la composicion del dataset de preentrenamiento ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de difusion). La innovacion principal es la integracion de destilacion y adaptacion en un unico esquema que funciona con muy pocos datos por dominio.

## Capacidades

- Generacion de imagenes en dominios especificos adaptados con 10 imagenes de ejemplo (Babies, Sunglasses, MetFaces, Cats).
- Generacion en pocos pasos de muestreo gracias al componente de destilacion.
- Adaptacion de dominio few-shot: transferencia de un modelo de difusion preentrenado a un dominio nuevo con datos minimos.
- Variantes con y sin target teacher para cada dominio, lo que permite elegir entre mayor fidelidad al dominio o mayor diversidad.
- No se documentan capacidades de texto, codigo, vision por comprension, tool calling ni agentes.

## Casos de uso

- Generacion de imagenes de un dominio concreto con muy pocos datos: por ejemplo, generar caras de bebes o gatos a partir de 10 imagenes de referencia, usando los checkpoints `FSIG/babies` o `FSIG/cats`. Es adecuado porque el metodo esta disenado precisamente para 10-shot.
- Prototipado rapido de datasets sinteticos: un equipo con un dominio nuevo y escaso puede adaptar el modelo con 10 imagenes y generar muestras adicionales para aumentar un dataset de entrenamiento.
- Aumento de datos en vision por computador: generar imagenes de una clase minoritaria (p. ej. gafas de sol) para equilibrar conjuntos de datos de clasificacion o deteccion.
- Investigacion en destilacion de modelos de difusion: usar los checkpoints como referencia reproducible para comparar variantes con y sin target teacher en los cuatro dominios publicados.
- Evaluacion de metodos few-shot: emplear las metricas FID e Intra-LPIPS reportadas como linea base para nuevos metodos de adaptacion de dominio.
- Generacion de imagenes en entornos con restricciones de computo: la destilacion reduce los pasos de muestreo, lo que resulta util cuando no se dispone de GPUs de gran capacidad para inferencia lenta.
- Experimentos de personalizacion de dominio en arte o estilo: el checkpoint `FSIG/metfaces` permite generar rostros con la estetica del dominio MetFaces a partir de 10 ejemplos.

## Benchmarks y rendimiento

Resultados reportados en la model card (FID a 5K muestras, menor es mejor; Intra-LPIPS, mayor es mejor):

| Dominio (10-shot) | Target teacher | FID ↓ | Intra-LPIPS ↑ |
|---|---|---|---|
| Babies | Si | 46.03 | 0.436 |
| Babies | No | 47.02 | 0.459 |
| Sunglasses | Si | 23.32 | 0.471 |
| Sunglasses | No | 25.81 | 0.486 |
| MetFaces | Si | 58.93 | 0.372 |
| MetFaces | No | 67.12 | 0.394 |
| Cats | Si | 61.60 | 0.334 |
| Cats | No | 211.08 | 0.400 |

No se han publicado en la informacion disponible resultados comparativos frente a otros metodos ni benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, no aplicables a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio completo ocupa 17,7 GB, lo que da una idea del orden de magnitud del almacenamiento, pero no de la VRAM necesaria por checkpoint.
- GPU recomendadas: no disponible. Al tratarse de un modelo de difusion para generacion de imagenes, se requiere una GPU con memoria suficiente para el checkpoint y el proceso de muestreo, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los pesos estan en formato PyTorch (`pytorch_model.bin`), por lo que el despliegue natural es mediante PyTorch y el codigo del repositorio github.com/yaramohamadi/uni-DAD. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de difusion de imagen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada frente a otros metodos de generacion de imagenes few-shot (como DreamBooth, Textual Inversion o adaptaciones de Stable Diffusion). La model card solo compara internamente las variantes con y sin target teacher para cada dominio, con los resultados de la tabla de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre dominios concretos (caras de bebes, gatos, rostros MetFaces), los sesgos del dataset de origen pueden trasladarse a las imagenes generadas.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la generacion de imagenes puede producir artefactos o contenidos no fieles al dominio, especialmente en dominios con FID alto (Cats sin target teacher: 211.08).
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto documentada.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribucion y sin garantias. Deben respetarse las condiciones de la licencia del modelo base de difusion del que deriva, no detallado en la informacion disponible.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes y fue creado en 2026, lo que indica que es un artefacto de investigacion reciente sin validacion comunitaria. Los pesos estan en formato `.bin` de PyTorch, sin versiones GGUF ni cuantizadas. La arquitectura base y los requisitos de hardware no estan documentados, lo que dificulta su integracion directa en produccion sin revisar el codigo del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/elbahramino/uni-DAD-FSIG
- Paper (arXiv): https://arxiv.org/abs/2511.18281
- Codigo: https://github.com/yaramohamadi/uni-DAD
