# Krokodilpirat/humanorbit-lora

## Resumen

HumanOrbit LoRA es un adaptador de tipo LoRA para el modelo de generacion de video imagen-a-video Wan 2.1 I2V 14B en su variante de 480p, desarrollado por Wan-AI (Alibaba). El adaptador, publicado por el usuario Krokodilpirat, implementa la capacidad descrita en el articulo "HumanOrbit: 3D Human Reconstruction as 360° Orbit Generation": dado un fotograma con una persona, el modelo genera una secuencia de video que simula una orbita de 360 grados de la camara alrededor del sujeto mientras este mantiene la misma pose.

El repositorio no contiene pesos de un modelo completo, sino dos archivos LoRA en formato safetensors (0,6 GB en total) que se aplican sobre el modelo base Wan2.1-I2V-14B-480P. Se trata de una copia con las claves renombradas al formato que espera ComfyUI (las claves originales de DiffSynth `blocks.N.*.lora_A.default.weight` se reescriben como `diffusion_model.blocks.N.*.lora_A.weight`, sin modificar los pesos). Se ofrecen dos variantes: una de 81 fotogramas (la configuracion del articulo) y otra de 41 fotogramas.

Es relevante porque permite reutilizar un modelo de video de 14 000 millones de parametros ya existente para una tarea muy especifica de reconstruccion y novela vista de personas, sin necesidad de reentrenar el modelo completo. No obstante, es un artefacto de investigacion con cero descargas y sin licencia publicada para los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusion (Wan 2.1 I2V), no disponible el detalle interno del adaptador |
| Parametros totales | No disponible (el LoRA pesa 0,6 GB en safetensors; el modelo base tiene 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (en video, 41 u 81 fotogramas por generacion) |
| Tipos de cuantizacion | No disponible (los archivos se distribuyen en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | other (sin licencia publicada para los pesos originales; tratar como solo investigacion) |
| Formato de pesos | safetensors (claves en formato ComfyUI) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre Wan2.1-I2V-14B-480P, un modelo de difusion para generacion de video condicionada por imagen. El LoRA modifica las capas del transformer del modelo base (bloques `diffusion_model.blocks.N`) para inducir el comportamiento de orbita de camara descrito en el articulo HumanOrbit. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card no los detalla.

La innovacion principal no reside en el adaptador en si, sino en el metodo HumanOrbit que reproduce: tratar la reconstruccion 3D de una persona como una generacion de orbita de 360 grados. El repositorio solo redistribuye los pesos re-clavados para ComfyUI, sin cambios en los valores. Se desconoce el rango del LoRA, el numero de pasos de entrenamiento y la resolucion exacta de entrenamiento mas alla de la indicada por el modelo base (480p).

## Capacidades

- Generacion de video imagen-a-video: a partir de una imagen de una persona, produce una secuencia que simula una orbita de camara de 360 grados alrededor del sujeto.
- Preservacion de la pose: el prompt de referencia indica que la persona mantiene la misma pose durante la orbita.
- Dos configuraciones de duracion: 41 fotogramas y 81 fotogramas (esta ultima, la del articulo).
- Integracion con ComfyUI: las claves estan reescritas para cargarse directamente como LoRA en flujos de ComfyUI sobre Wan 2.1 I2V.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues; es un adaptador puramente visual.

## Casos de uso

- Reconstruccion de novela vista de personas: dado un unico fotograma de un sujeto, generar una orbita de 360 grados que permita inspeccionar su geometria desde varios angulos, util en captura de movimiento o escaneo ligero.
- Previsualizacion de personajes en videojuegos y animacion: generar una vuelta completa alrededor de un modelo o actor para validar su aspecto antes de producir el asset definitivo.
- Efectos de camara en postproduccion: insertar una orbita sintetica alrededor de un actor en una escena sin necesidad de rodar con una grua o un rig circular.
- Prototipado de anuncios y contenido para redes: crear clips de producto o persona con movimiento orbital a partir de una sola imagen, reduciendo coste de rodaje.
- Investigacion en reconstruccion 3D: usar las salidas como entrada para pipelines de fotogrametria o NeRF, aprovechando la cobertura angular que aporta la orbita.
- Docencia y demostraciones de modelos generativos: ilustrar como un LoRA sobre un modelo de difusion de video puede inducir un movimiento de camara concreto sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA en si ocupa 0,6 GB, pero requiere cargar el modelo base Wan2.1-I2V-14B-480P (14 000 millones de parametros) para funcionar.
- VRAM estimada para inferencia: no disponible de forma oficial; un modelo de difusion de video de 14B en precision completa excede con holgura las GPU de consumo, por lo que se necesita cuantizacion o GPUs de datacenter.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del modelo base, se orienta a A100/H100 o equivalentes con suficiente memoria.
- No cabe en GPU de consumo en precision completa; requeriria cuantizacion agresiva, cuyo soporte no se documenta en la model card.
- Opciones de despliegue: ComfyUI (formato de claves preparado para ello); el resto de runners (DiffSynth, vLLM, llama.cpp, Ollama, TGI) no se detallan para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/duracion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HumanOrbit LoRA (este) | LoRA sobre 14B | 41 u 81 fotogramas | Orbita 360 de personas sobre I2V | other (solo investigacion) | Hugging Face, 0 descargas |
| Wan2.1-I2V-14B-480P (base) | 14B | No disponible | Imagen-a-video general | No disponible | Hugging Face (Wan-AI) |
| Alternativas de orbita 360 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros LoRA comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia: la model card indica que los pesos originales no tienen licencia publicada y deben tratarse como solo investigacion; el uso comercial no esta autorizado de forma explicita.
- Es un adaptador, no un modelo autonomo: sin el modelo base Wan2.1-I2V-14B-480P no funciona.
- Cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion comunitaria.
- Solo se documenta el prompt de orbita; se desconoce su robustez ante otras poses, imagenes o condiciones de iluminacion.
- Riesgo de artefactos y alucinacion visual en las vistas laterales y traseras, tipico de la generacion de vistas noveles.
- No se documentan sesgos demograficos ni de otro tipo, pero al ser un modelo de reconstruccion de personas puede heredar los sesgos del dataset del modelo base.
- No hay informacion sobre idiomas, cuantizacion ni latencia, lo que dificulta planificar su despliegue.
- Las claves estan adaptadas a ComfyUI; usarlo en otros frameworks requiere revertir el renombrado de claves.

## Enlaces

- Hugging Face: https://huggingface.co/Krokodilpirat/humanorbit-lora
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P
- Articulo HumanOrbit: https://arxiv.org/html/2602.24148v1
- Repositorio GitHub: https://github.com/otiek/HumanOrbit
