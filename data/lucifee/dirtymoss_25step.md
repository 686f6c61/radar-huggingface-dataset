# Lucifee/DirtyMoss_25step

## Resumen

DirtyMoss 25step es un modelo de difusion texto-a-imagen (pipeline `text-to-image`) desarrollado por el usuario Lucifee, que publica versiones cuantizadas en GGUF de la serie DirtyMoss (V2 y V3) creadas originalmente por Sateluco. El repositorio no contiene los pesos originales en FP16, sino conversiones a Q8 calibradas con Importance Matrix (iMatrix) y orientadas a inferencia en dispositivos moviles con 16 GB o mas de RAM.

El modelo resuelve un problema concreto: llevar un modelo de difusion de tipo DiT (Diffusion Transformer) a hardware movil sin degradar en exceso la calidad de generacion. La calibracion iMatrix ajusta la precision de cuantizacion segun la importancia real de las activaciones durante la inferencia, lo que segun la model card reduce artefactos y mejora la fidelidad facial y las microtexturas de la piel.

El checkpoint esta ajustado a 25 pasos de muestreo y se distribuye en un unico archivo GGUF de aproximadamente 5,6 GB, con 5.082.308.608 parametros segun los metadatos del Hub. Su relevancia actual radica en que permite ejecutar generacion de imagenes local en moviles mediante runners compatibles con GGUF, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer); arquitectura original de DirtyMoss V2/V3 atribuida a Sateluco |
| Parametros totales | 5.082.308.608 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | Q8 con calibracion iMatrix (GGUF); pesos originales en FP16 |
| Idiomas soportados | no disponible (no aplica; generacion de imagen) |
| Licencia | openrail |
| Formato de pesos | GGUF (fp16_Q8_imat) |
| Pasos de muestreo recomendados | 20-25 (base ajustada a 25 pasos) |
| Tamano del repositorio | 5,6 GB |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusion de tipo DiT (Diffusion Transformer), segun la referencia de la model card a "GGUF-compatible mobile DiT loaders". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO; estos datos no estan publicados en la informacion disponible.

La innovacion tecnica destacable es la cuantizacion con Importance Matrix (iMatrix): un proceso de calibracion que ajusta dinamicamente la precision de cuantizacion en funcion de la importancia de las activaciones de los pesos durante la inferencia. Segun el autor, esto reduce la degradacion de calidad respecto a una cuantizacion Q8 estandar, con estructuras faciales mas limpias, menos artefactos y mayor fidelidad estetica en hardware movil. El checkpoint esta ajustado especificamente para 25 pasos de muestreo.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante difusion.
- Ajuste fino orientado a retratos y fidelidad facial, con enfasis declarado en rostros de Asia Oriental.
- Reproduccion de microtexturas de piel, poros y texturas "candid" segun la model card.
- Inferencia en dispositivo movil con 16 GB o mas de RAM mediante runners GGUF compatibles con DiT (por ejemplo, Nightmare).
- Control de muestreo mediante samplers (`er_sde`, `euler`) y schedulers (`bong_tangent`, `simple`, `beta`).
- Guiado por CFG en el rango tipico de 1,0 a 2,0 segun recomendaciones del modelo base.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Generacion de retratos en movil sin conexion: el modelo cabe en un telefono con 16 GB de RAM y permite crear retratos fotorrealistas localmente con 20-25 pasos, sin enviar prompts ni imagenes a un servidor externo.
- Prototipado rapido de personajes para ilustracion: con 25 pasos y CFG bajo (1,0-2,0) se obtienen borradores de alta fidelidad facial utiles para iterar sobre diseno de personajes antes de pasar a un modelo mayor.
- Aplicaciones de privacidad por diseno: al ejecutarse en el dispositivo, es adecuado para apps que generan avatares o retratos sin salida de datos a la nube, cumpliendo requisitos de tratamiento local de datos personales.
- Demos educativas de difusion en movil: permite mostrar en un telefono como funciona un DiT cuantizado con iMatrix y comparar visualmente Q8 calibrado frente a cuantizaciones sin calibrar.
- Generacion de imagenes de referencia para diseno de producto o moda: las microtexturas de piel y la consistencia anatomica declaradas lo hacen util para tableros de referencia esteticos en movilidad.
- Integracion en pipelines de arte generativo offline: mediante runners GGUF compatibles con DiT se puede encadenar la generacion con postprocesado local en flujos de trabajo sin dependencia de API.
- Evaluacion de tecnicas de cuantizacion: el repositorio sirve como caso practico para estudiar el impacto de iMatrix en la calidad percibida de un modelo de difusion Q8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el autor indica que las versiones Q8 estan pensadas para dispositivos moviles con 16 GB o mas de RAM; el archivo GGUF ocupa aproximadamente 5,6 GB, por lo que se necesita margen adicional para activaciones y buffers de inferencia.
- GPU recomendadas: no se especifican GPU de escritorio; el objetivo declarado es hardware movil con 16 GB+ de RAM.
- Compatibilidad con GPU de consumo: no hay datos publicados sobre ejecucion en RTX 4090, RTX 3090 u otras; al ser un GGUF de 5,6 GB deberia caber en GPUs de consumo con 8 GB o mas de VRAM, pero no esta verificado en la informacion disponible.
- Opciones de despliegue: runner Nightmare u otros loaders GGUF compatibles con DiT en movil. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles. El modelo esta ajustado a 20-25 pasos de muestreo, lo que acota el coste computacional por imagen, pero no se publican tiempos medidos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa de la misma categoria (modelos de difusion texto-a-imagen cuantizados para inferencia local), podrian citarse familias como Stable Diffusion en formato GGUF, pero no se han encontrado en la informacion disponible datos que permitan comparar parametros, contexto, rendimiento o licencia de forma rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: la model card enfatiza la fidelidad facial de rostros de Asia Oriental, lo que sugiere un sesgo de entrenamiento hacia ese grupo demografico; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomias incorrectas, artefactos y detalles inconsistentes, especialmente en cuantizacion Q8 frente a FP16.
- Limitaciones de idioma: no aplica en sentido estricto, pero no se documenta el soporte multilingue de los prompts.
- Restricciones de licencia: licencia openrail, que impone condiciones de uso (incluidas restricciones sobre usos prohibidos y requisitos de atribucion); debe revisarse el texto completo antes de uso comercial.
- Atribucion: los pesos originales se atribuyen a Sateluco (DirtyMoss V2/V3); este repositorio solo empaqueta y cuantiza, por lo que las condiciones del modelo base pueden anadirse a las de openrail.
- Caveat de produccion: no hay benchmarks publicados, por lo que la calidad real frente a FP16 no esta cuantificada; el ajuste a 25 pasos implica que usar menos pasos puede degradar la salida.
- Compatibilidad limitada: requiere runners GGUF especificos para DiT en movil (Nightmare u otros); el soporte en herramientas de escritorio no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Lucifee/DirtyMoss_25step
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
