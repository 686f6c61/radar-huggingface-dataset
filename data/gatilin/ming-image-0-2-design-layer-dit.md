# gatilin/ming-image-0.2-design-layer-dit

## Resumen

Ming-Image-0.2-Design-Layer diffusion transformer es un repositorio derivado que contiene los pesos del transformador de difusion (DiT) del modelo Ming-Image-0.2-Design-Layer, publicado originalmente por inclusionAI. Este repositorio, mantenido por el usuario gatilin, extrae los nueve fragmentos originales en FP32 del DiT y los empaqueta junto con el codigo fuente necesario para cargarlos, pero no incluye el VAE, el modelo multimodal, el acondicionamiento de imagen, el conector ni el planificador. El modelo esta disenado para descomponer imagenes en capas RGBA editables, incluyendo descomposicion guiada por cajas, y admite salida multifotograma mediante padding aprendido.

El modelo resuelve el problema de la separacion de una imagen plana en capas editables (por ejemplo, para edicion grafica por capas), una tarea relevante para flujos de trabajo de diseno y retoque. Con 6.154.908.736 parametros en el DiT, los pesos en FP32 ocupan aproximadamente 24,6 GB, lo que exige memoria considerable para la carga completa. La licencia es MIT, lo que facilita el uso comercial, aunque el repositorio solo proporciona el componente DiT y depende del proyecto original Ming-Image para el resto del pipeline.

La relevancia de este repositorio es principalmente practica para investigadores que quieran reutilizar los pesos del DiT con verificacion de integridad (SHA-256 y coincidencia de 521 claves de tensor) y con un estudio controlado de atencion sobre COCO128. No es un modelo autonomo: sin el VAE, el acondicionamiento y el planificador del proyecto original, no puede ejecutar inferencia completa de descomposicion de capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) |
| Parametros totales | 6.154.908.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP32; el modelo base Design usa BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT (los archivos fuente con cabeceras Apache-2.0 conservan su licencia separada) |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

La arquitectura es un diffusion transformer (DiT) con 521 claves de tensor, de las cuales 519 son compartidas con Ming-Image-0.2-Design y dos son tensores de padding aprendido especificos de la variante Layer. Los pesos originales estan almacenados en FP32, mientras que la variante Design los almacena en BF16. El repositorio conserva la configuracion fuente y el codigo oficial del commit `859376435bb8215184ee83cdb861ae61a65c3e71`. El modelo esta pensado para descomposicion de imagenes en capas RGBA editables, con soporte de descomposicion guiada por cajas, salida multifotograma y padding aprendido.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que no se ejecuto ninguna prueba de descomposicion real de imagen completa, multifotograma ni de calidad; la verificacion se limito a la coincidencia de claves y formas, la carga estricta del patch embedding, el timestep embedding, el primer bloque DiT y la proyeccion final sobre tokens sinteticos en CPU FP32, y a la comprobacion de que los tensores de padding aprendido son finitos. El estudio de atencion controlado sobre COCO128 comparo las distribuciones de atencion entre Layer y Design en las capas 0, 14 y 29, obteniendo divergencias de Jensen-Shannon de 0,001341, 0,009269 y 0,017440 nats respectivamente, un orden que se mantuvo en las 128 imagenes.

## Capacidades

- Generacion y descomposicion de imagenes en capas RGBA editables.
- Descomposicion guiada por cajas (box-guided decomposition).
- Salida multifotograma con padding aprendido.
- Reutilizacion de pesos del DiT para investigacion de atencion y sensibilidad local.
- No incluye VAE, modelo multimodal, acondicionamiento de imagen, conector ni planificador; estas capacidades dependen del proyecto original Ming-Image.
- No se documentan capacidades de texto, codigo, matematicas, tool calling, agentes ni multilingues.

## Casos de uso

- Investigacion de mecanismos de atencion: el repositorio permite comparar las distribuciones de atencion entre las variantes Layer y Design en capas concretas, con resultados reproducibles sobre COCO128 y divergencias de Jensen-Shannon documentadas.
- Verificacion de integridad de pesos: los SHA-256 y la coincidencia de 521 claves y formas permiten auditar la extraccion de los nueve fragmentos originales frente a los espejos oficiales de ModelScope y Hugging Face.
- Desarrollo de pipelines de descomposicion por capas: integrando estos pesos DiT con el VAE y el planificador del proyecto Ming-Image, se puede construir un flujo de separacion de imagenes en capas RGBA editables.
- Edicion grafica por capas: una vez completado el pipeline con el VAE `gatilin/ming-image-0.2-design-rgba-vae`, el DiT puede emplearse para generar capas separadas que un editor pueda manipular de forma independiente.
- Descomposicion guiada por cajas: util para flujos donde el usuario delimita regiones y el modelo separa los objetos correspondientes en capas.
- Experimentacion con salida multifotograma: el padding aprendido permite explorar la generacion de varias capas o fotogramas en una sola pasada, aunque no se ha validado la calidad de esta funcion.
- Reproduccion de estudios de sensibilidad local: el protocolo de atencion aislada por bloques sirve como base para experimentos controlados de interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa es la divergencia de Jensen-Shannon entre las distribuciones de atencion de Layer y Design en COCO128:

| Capa (indice cero) | Divergencia media JS (nats) |
|---|---|
| 0 | 0,001341 |
| 14 | 0,009269 |
| 29 | 0,017440 |

Esta comparacion es un estudio de sensibilidad local controlada, no una evaluacion de calidad de tarea ni una trayectoria de difusion completa.

## Requisitos de hardware

- VRAM estimada: los pesos FP32 ocupan aproximadamente 24,6 GB; la carga completa requiere memoria adicional sustancial para activaciones y estados intermedios.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano de los pesos, se requiere una GPU con al menos 24 GB para los pesos y margen adicional, o bien estrategias de carga por fragmentos.
- GPU de consumo: no se confirma que quepa en GPU de consumo; 24,6 GB en FP32 supera la VRAM de la mayoria de tarjetas consumer de 24 GB una vez anadidas las activaciones.
- Opciones de despliegue: carga mediante `from component import load_dit; model = load_dit(".")` con `requirements.txt`; el pipeline completo requiere el proyecto original Ming-Image para acondicionamiento, escalado del VAE, empaquetado de imagen y planificador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ming-Image-0.2-Design-Layer DiT (este repo) | 6.154.908.736 | no disponible | MIT | Hugging Face (gatilin) |
| Ming-Image-0.2-Design DiT | no disponible (519 claves compartidas) | no disponible | no disponible | Hugging Face (gatilin) |
| Ming-Image-0.2-Design-Layer (original) | no disponible | no disponible | no disponible | Hugging Face (inclusionAI) |

La comparacion con Design muestra 519 claves de tensor compartidas con formas coincidentes y dos tensores de padding adicionales en Layer; diez tensores compartidos seleccionados presentaron valores numericos distintos tras la conversion a BF16, aunque se trata de una muestra no exhaustiva. No se dispone de datos de rendimiento comparativo de tarea.

## Limitaciones y advertencias

- El repositorio no es un modelo autonomo: carece de VAE, modelo multimodal, acondicionamiento de imagen, conector y planificador, por lo que no puede ejecutar inferencia completa de descomposicion de capas por si solo.
- No se ha ejecutado ninguna prueba de descomposicion real de imagen completa, multifotograma ni de calidad; la validacion se limita a comprobaciones estructurales y de carga parcial en CPU FP32.
- Los pesos en FP32 ocupan unos 24,6 GB y la carga completa exige memoria adicional sustancial, lo que puede provocar fallos de OOM en hardware limitado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- La licencia MIT facilita el uso comercial, pero los archivos fuente con cabeceras Apache-2.0 conservan una licencia separada que debe respetarse.
- La comparacion de atencion es un estudio de sensibilidad local sobre COCO128, un conjunto de conveniencia, y no una evaluacion causal ni de calidad de tarea.
- No se han publicado resultados de benchmarks de tarea en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatilin/ming-image-0.2-design-layer-dit
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Modelo Design: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- VAE RGBA separado: https://huggingface.co/gatilin/ming-image-0.2-design-rgba-vae
- DiT de Design: https://huggingface.co/gatilin/ming-image-0.2-design-dit
- Proyecto Ming-Image (codigo oficial): https://github.com/inclusionAI/Ming-Image
