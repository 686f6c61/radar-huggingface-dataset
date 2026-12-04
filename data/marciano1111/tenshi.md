# marciano1111/tenshi

## Resumen

Tenshi es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2, publicado por el usuario marciano1111 en Hugging Face. El adaptador ensena un concepto concreto, invocado mediante el token `tenshi`, y esta entrenado sobre los pesos de Krea 2 RAW, aunque los ejemplos de la model card se generan con la variante Krea 2 Turbo en 8 pasos de inferencia. El repositorio ocupa 0,8 GB y se distribuye bajo licencia Apache 2.0.

Se trata de un artefacto de personalizacion, no de un modelo fundacional: su utilidad depende por completo del modelo base Krea 2, que debe cargarse por separado. Es relevante para quienes ya trabajan con el ecosistema Krea 2 y quieren incorporar un concepto visual especifico sin reentrenar el modelo completo, aprovechando la infraestructura de `diffusers` y el formato de plantilla `sd-lora`.

La informacion publicada es muy escasa: no se detallan el dataset de entrenamiento, el numero de pasos, la resolucion nativa ni los hiperparametros. La ficha refleja por tanto lo que el autor documenta y marca explicitamente como no disponible todo lo demas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen (Krea 2) |
| Parametros totales | no disponible (depende del modelo base Krea 2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a difusion texto-a-imagen; el limite practico lo fija la longitud del prompt del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos LoRA compatibles con `diffusers` (carga via `load_lora_weights`); repo de 0,8 GB |

## Arquitectura y entrenamiento

El artefacto es un LoRA de DreamBooth, es decir, un conjunto de matrices de bajo rango inyectadas en las capas del modelo base Krea 2 para especializarlo en un concepto concreto. El entrenamiento se realizo sobre Krea 2 RAW y la inferencia de los ejemplos documentados se hizo sobre Krea 2 Turbo con 8 pasos y `guidance_scale=0.0`, lo que sugiere que el autor busca compatibilidad con el modo de muestreo rapido del ecosistema Krea 2.

No se especifican el numero de imagenes de entrenamiento, el numero de pasos, la tasa de aprendizaje, la resolucion ni si se aplicaron tecnicas adicionales como regularizacion por clase o aumento de datos. Tampoco se documenta si el adaptador afecta a todas las capas de atencion o solo a un subconjunto. Toda esta informacion figura como no disponible.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el concepto `tenshi`, activado mediante el token de disparo homonimo.
- Personalizacion de un concepto visual concreto sobre el modelo base Krea 2, sin necesidad de reentrenar el modelo completo.
- Compatibilidad con el pipeline `Krea2Pipeline` de `diffusers` y carga mediante `load_lora_weights`.
- Funcionamiento tanto sobre Krea 2 Turbo (8 pasos, `guidance_scale=0.0`) como, segun el autor, sobre Krea 2 RAW.
- Composicion de escenas: los ejemplos muestran el concepto en interiores (mesa de madera), exteriores (hierba) y primer plano sobre fondo liso.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking; no aplican a un adaptador de difusion.

## Casos de uso

- Prototipado de personajes o productos: cargar el LoRA sobre Krea 2 Turbo y generar variaciones del concepto `tenshi` en distintos entornos para validar direccion de arte antes de producir assets finales.
- Generacion de imagenes de catalogo: usar el token `tenshi` junto con descripciones de fondo ("on a wooden table indoors") para obtener fotografia de producto coherente con el concepto entrenado.
- Ilustracion editorial y conceptual: combinar el adaptador con prompts de escena para integrar el concepto en composiciones de articulo o blog, aprovechando la generacion en 8 pasos de Turbo.
- Pruebas de integracion en pipelines de `diffusers`: servir de ejemplo minimo de carga de LoRA sobre `Krea2Pipeline` para validar flujos de inferencia en un entorno de CI o de prototipado.
- Experimentacion academica con DreamBooth: usar el adaptador como caso de estudio de personalizacion de bajo rango sobre un modelo de difusion reciente, comparando resultados RAW frente a Turbo.
- Generacion de material para redes o mockups: producir rapidamente imagenes del concepto en primer plano sobre fondo neutro, utiles para maquetas y presentaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Krea 2, que debe cargarse completo. El LoRA anade una sobrecarga pequena (repo de 0,8 GB) sobre la memoria del modelo base.
- GPU recomendadas: no disponibles para Krea 2. Como referencia general para difusion texto-a-imagen de gran tamano, se suele requerir una GPU con 16 GB o mas de VRAM, pero este dato no esta confirmado para este modelo base.
- Compatibilidad con GPU de consumo: no confirmada. Depende del modelo base y de si existe una variante cuantizada o un modo de offload en `diffusers`.
- Opciones de despliegue: `diffusers` con `Krea2Pipeline` (metodo documentado por el autor). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a difusion.
- Latencia y throughput: no disponibles. El autor indica 8 pasos de inferencia en Krea 2 Turbo, pero no publica tiempos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de DreamBooth sobre Krea 2) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Dependencia total del modelo base Krea 2: el adaptador no funciona de forma autonoma y requiere cargar Krea 2 RAW o Turbo por separado.
- Documentacion minima: no se detallan dataset, hiperparametros ni resolucion de entrenamiento, lo que dificulta reproducir o auditar el resultado.
- Riesgo de sobreajuste al concepto: al ser un LoRA de concepto unico, puede forzar la aparicion del token `tenshi` en prompts no relacionados o degradar la diversidad de las generaciones.
- Sesgos: no documentados; al heredar el modelo base, puede reproducir los sesgos de su dataset de entrenamiento, que no se especifica.
- Alucinacion visual: como todo modelo de difusion, puede generar detalles anatomicos o fisicos incoherentes, especialmente en composiciones complejas.
- Idiomas: no se declaran idiomas soportados; los ejemplos estan en ingles y no hay evidencia de buen rendimiento con prompts en castellano.
- Licencia: Apache 2.0 para el adaptador, pero el uso comercial del modelo base Krea 2 debe verificarse por separado, ya que su licencia puede imponer condiciones adicionales.
- Madurez: 18 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/marciano1111/tenshi
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Variante Turbo citada en la model card: https://huggingface.co/krea/Krea-2-Turbo
