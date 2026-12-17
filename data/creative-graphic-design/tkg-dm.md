# creative-graphic-design/tkg-dm

## Resumen

TKG-DM (Training-free Chroma-Key Generation with Diffusion Models) es un metodo de muestreo sin entrenamiento que permite generar imagenes con fondo de croma verde (chroma-key) utilizando como base Stable Diffusion 1.5 y SDXL. Lo desarrollan Ryugo Morita, Stanislav Frolov, Brian Bernhard Moser, Takahiro Shirakawa, Ko Watanabe, Andreas Dengel y Jinjia Zhou, y se publica a traves de la organizacion creative-graphic-design en Hugging Face bajo la libreria diffusers.

El metodo desplaza el ruido latente inicial mediante una mascara gaussiana centrada antes del proceso de denoising, de modo que el resultado final incluye un fondo verde uniforme listo para composicion. El parametro `target_shift` controla la intensidad del desplazamiento (0,07 para SD 1.5 y 0,11 para SDXL). No se publican pesos propios del modelo: el repositorio es solo de codigo y la inferencia utiliza los checkpoints base de Stable Diffusion, que conservan sus licencias originales.

La relevancia practica radica en que evita entrenar o ajustar un modelo especifico para generar fondos extraibles, manteniendo las interfaces estandar de carga y generacion DDIM de diffusers. El trabajo ha sido aceptado en CVPR 2025 (arXiv:2411.15580).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Metodo de muestreo sobre modelos de difusion (Stable Diffusion 1.5 y SDXL) |
| Parametros totales | No disponible (depende del checkpoint base: SD 1.5 o SDXL) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; condicionamiento por prompt de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (prompts) |
| Licencia | Apache-2.0 (codigo); los checkpoints base conservan sus licencias upstream |
| Formato de pesos | No se distribuyen pesos propios; se usan los checkpoints de SD 1.5 y SDXL en el formato de diffusers |

## Arquitectura y entrenamiento

TKG-DM no es un modelo entrenado, sino un procedimiento de muestreo training-free. Sobre un modelo de difusion base (Stable Diffusion 1.5 o SDXL), el metodo aplica una mascara gaussiana centrada al ruido latente inicial antes de la fase de denoising. Este desplazamiento sesga la generacion hacia un fondo de croma verde uniforme, manteniendo intactas las interfaces estandar de diffusers y la generacion con DDIM.

El parametro `target_shift` regula la fuerza del desplazamiento: el articulo reporta 0,07 para ambas familias, donde 0,07 incrementa la proporcion de valores positivos en siete puntos porcentuales. La implementacion del autor para SDXL usa 0,11, valor que constituye el default del pipeline SDXL y la referencia de paridad end-to-end; SD 1.5 emplea 0,07 porque el repositorio del autor no incluye un pipeline para SD 1.5. No hay datos de entrenamiento propios ni fases de RLHF o DPO, ya que el metodo no entrena ningun parametro.

## Capacidades

- Generacion de imagenes text-to-image con fondo de croma verde extraible para composicion.
- Compatible con dos familias de checkpoints: Stable Diffusion 1.5 y SDXL.
- Integracion con la libreria diffusers mediante pipelines estandar y generacion DDIM.
- Control de la fuerza del fondo verde a traves del parametro `target_shift`.
- Condicionamiento exclusivamente por prompt de texto en ingles.
- No incluye tool calling, soporte de agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Generacion de assets para diseno grafico: el modelo produce figuras sobre fondo verde que se pueden recortar y componer en flujos de diseno, aprovechando la mascara gaussiana para obtener un croma uniforme sin entrenamiento adicional.
- Composicion automatizada en pipelines de produccion: al usar las interfaces estandar de diffusers, el pipeline puede integrarse en scripts que generen imagenes con fondo extraible y las pasen a una etapa de keying y composicion.
- Prototipado rapido de material grafico: permite obtener borradores de primer plano para revision humana antes de editar, tal como recomienda la model card para uso downstream.
- Generacion de variantes controladas: fijando checkpoint base, scheduler, `target_shift`, dimensiones, semilla, precision y pasos de inferencia se pueden reproducir y comparar resultados de forma sistematica.
- Investigacion sobre muestreo training-free: el metodo sirve como referencia reproducible para estudiar como el desplazamiento del ruido latente inicial afecta a la segregacion de fondo y primer plano.
- Evaluacion comparativa de checkpoints: al soportar SD 1.5 y SDXL con el mismo procedimiento, permite comparar calidad de croma y fidelidad del sujeto entre ambas familias bajo condiciones equivalentes.
- Generacion de material para montaje de video o presentaciones: los fondos verdes permiten aplicar keying en postproduccion sobre imagenes generadas como borradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del checkpoint base seleccionado (SD 1.5 o SDXL) y de la precision empleada.
- GPU recomendadas: no disponible; al apoyarse en SD 1.5 y SDXL, los requisitos son los de esos checkpoints, pero la informacion no detalla GPU concretas.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; depende del checkpoint base y de la precision.
- Opciones de despliegue: pipelines de diffusers con generacion DDIM; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos propios | Licencia | Disponibilidad |
|---|---|---|---|---|
| TKG-DM | Metodo de muestreo training-free sobre SD 1.5 / SDXL | No (solo codigo) | Apache-2.0 (codigo); base con licencia upstream | Hugging Face (code-only) y GitHub del autor |
| Stable Diffusion 1.5 | Modelo text-to-image base | Si | Licencia upstream de Stability AI | Hugging Face (stable-diffusion-v1-5/stable-diffusion-v1-5) |
| SDXL base 1.0 | Modelo text-to-image base | Si | Licencia upstream de Stability AI | Hugging Face (stabilityai/stable-diffusion-xl-base-1.0) |

La comparativa con alternativas especificas de generacion de croma no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no garantiza que todas las salidas tengan un fondo uniformemente extraible.
- No ofrece garantia de seguridad ni establece derechos sobre el contenido generado.
- El comportamiento de generacion hereda los datos de entrenamiento, sesgos, licencia y terminos de acceso del checkpoint base elegido.
- El repositorio del autor no declara licencia; el paquete no redistribuye su codigo fuente.
- Los resultados varian segun checkpoint, scheduler, dispositivo, precision y versiones de libreria.
- Solo admite prompts en ingles.
- Se recomienda inspeccionar cada imagen generada antes de componerla y registrar checkpoint base, revision, scheduler, `target_shift`, dimensiones, semilla, precision y pasos de inferencia para comparar resultados.
- No se distribuyen pesos propios de TKG-DM; es necesario disponer de los checkpoints base de SD 1.5 o SDXL y aceptar sus terminos.

## Enlaces

- Hugging Face: https://huggingface.co/creative-graphic-design/tkg-dm
- Paper (arXiv): https://arxiv.org/abs/2411.15580
- Repositorio del autor: https://github.com/ryugo417/TKG-DM
- Paquete de instalacion (design-generators): https://github.com/creative-graphic-design/design-generators/archive/6041a98a850b7491d695eeb8d2ceb0c29fd45fd6.zip#subdirectory=models/tkg-dm
- SD 1.5 base weights: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- SDXL base weights: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Documentacion de diffusers: https://huggingface.co/docs/diffusers/index
