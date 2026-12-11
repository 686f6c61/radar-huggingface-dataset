# AI-KSK/ksk-video-273-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo de IA en el sentido estricto, sino una coleccion de seis flujos de trabajo (workflows) para ComfyUI orientados al acabado y escalado de imagenes generadas con Krea 2. Lo publica el usuario AI-KSK como material complementario de un episodio tutorial (el 273 de su serie) distribuido en YouTube y Bilibili, y sirve como puente entre el contenido audiovisual y los archivos JSON que el espectador puede importar directamente en ComfyUI.

Los grafos cubren la fase de "acabado" del pipeline: un flujo central de desbloqueo de textura, un grafo que combina los modelos Turbo y RAW en una sola pasada, un motor de muestreo que mezcla Clownshark con WanVAE, una cadena de escalado a 4K/6K y dos rutas bifasicas que arrancan con RAW y convergen con Turbo. El objetivo declarado es llevar una imagen base a resoluciones de gran formato manteniendo detalle de textura.

Es relevante para quienes ya trabajan con Krea 2 en ComfyUI y buscan recetas reproducibles de upscaling y refinado, aunque conviene tener claro que el repo no incluye pesos de modelo, sino unicamente los JSON de los grafos (el tamano del repositorio es de 0,0 GB) y las portadas promocionales del episodio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; son grafos de ComfyUI) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun la model card) |
| Licencia | other |
| Formato de pesos | JSON de workflows de ComfyUI (no hay pesos: safetensors, GGUF u otros no estan incluidos) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: no hay un modelo entrenado en este repositorio. Lo que se distribuye son seis archivos JSON de grafos de ComfyUI, cada uno con un numero distinto de nodos (13, 13, 11, 28, 21 y 15 respectivamente, segun el recuento del propio autor sobre los JSON enviados). Los grafos hacen referencia a modelos externos de terceros (Krea 2 en sus variantes Turbo y RAW, Clownshark y WanVAE) que el usuario debe tener instalados por su cuenta.

La cadena de escalado a 4K/6K depende de los paquetes de nodos personalizados UltimateSDUpscale y CR Upscale, ademas de un nodo de expresion matematica, por lo que su funcionamiento requiere tener esas extensiones instaladas en ComfyUI. Los ajustes de sampler incluidos en los JSON son los valores "tal cual" del episodio, y las rutas bifasicas estan disenadas explicitamente en dos etapas (RAW para el borrador y Turbo para la convergencia). No se documenta ningun proceso de entrenamiento, dataset ni tecnica de alineacion, porque no existe tal proceso en este artefacto.

## Capacidades

- Importacion directa en ComfyUI de seis grafos listos para usar como punto de partida o referencia.
- Desbloqueo de textura con control condicional mejorado (grafo de 13 nodos).
- Combinacion de los modelos Turbo y RAW de Krea 2 en un unico grafo (13 nodos).
- Muestreo hibrido Clownshark x WanVAE para acabado de imagen (11 nodos).
- Cadena de escalado a 4K/6K con UltimateSDUpscale, CR Upscale y nodo de expresion matematica (28 nodos).
- Dos rutas bifasicas RAW -> Turbo para borrador y convergencia final (21 y 15 nodos).
- Material de referencia visual: portadas promocionales del episodio en `covers/` (cover_01 a cover_10), en chino original.
- No incluye pesos de modelo, LoRAs, VAEs ni checkpoints; el usuario debe aportar los modelos base.

## Casos de uso

- Reproducir el tutorial del episodio 273: importar los JSON en ComfyUI y seguir el orden indicado (textura -> modelo fusionado -> motor de muestreo -> escalado 4K/6K -> rutas bifasicas) para replicar exactamente lo que se muestra en el video.
- Acabado de imagenes generadas con Krea 2: usar el grafo de textura (13 nodos) como paso final sobre una imagen ya generada para recuperar detalle fino antes de entregar.
- Escalado a gran formato para impresion o wallpapers: la cadena de 28 nodos con UltimateSDUpscale y CR Upscale esta pensada para llevar una imagen a 4K o 6K manteniendo coherencia.
- Prototipado de pipelines bifasicos: los grafos RAW x Turbo (21 y 15 nodos) sirven como plantilla para experimentar con generacion en dos etapas (borrador rapido y refinado).
- Base para customizacion propia: al ser JSON editables, un desarrollador puede tomar el grafo de muestreo Clownshark x WanVAE y sustituir nodos o modelos para adaptarlo a su flujo.
- Comparacion de estrategias de upscaling: tener las seis variantes en un mismo repo permite evaluar cual da mejor relacion calidad/tiempo en un caso concreto.
- Material didactico: util para quien quiera estudiar como se estructuran grafos complejos de ComfyUI con nodos personalizados y expresiones matematicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende enteramente de los modelos que el usuario cargue en los grafos (Krea 2 Turbo/RAW, Clownshark, WanVAE) y de la resolucion objetivo (4K/6K exige mas memoria que una generacion estandar).
- GPU recomendadas: no disponible en la model card. Por la naturaleza de las tareas (upscaling a 4K/6K y modelos de difusion), es previsible que se necesite una GPU con bastante VRAM, pero el autor no da cifras.
- Cabeza en GPU de consumo: no confirmado. Sin datos del autor no se puede asegurar; a 4K/6K el escalado suele requerir tecnicas de tiling (UltimateSDUpscale las soporta) que reducen el pico de VRAM.
- Opciones de despliegue: ComfyUI es el unico entorno previsto. Se requieren los paquetes de nodos personalizados UltimateSDUpscale y CR Upscale, ademas de un nodo de expresion matematica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Alternativa | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK/ksk-video-273-comfyui-workflows (este repo) | Coleccion de workflows ComfyUI | no aplica | no aplica | other | Hugging Face, ModelScope, Civitai |
| Repos de workflows ComfyUI de otros creadores | Coleccion de workflows | no aplica | no aplica | variable | Civitai, GitHub, foros |
| Modelos base Krea 2 (Turbo / RAW) | Modelo de difusion de imagen | no disponible | no disponible | no disponible | Requeridos como dependencia externa |

No se dispone de datos cuantitativos para una comparativa de rendimiento; la comparacion se limita a la naturaleza del artefacto (workflows, no modelos).

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, no se puede ejecutar por si solo y no produce inferencia sin los modelos base y los nodos personalizados instalados.
- Dependencia de terceros: sin UltimateSDUpscale, CR Upscale y el nodo de expresion matematica, la cadena de escalado no funciona.
- Licencia "other": no se especifican terminos concretos; antes de uso comercial conviene contactar con el autor o revisar la licencia de cada modelo base implicado.
- Contenido promocional y enlaces de afiliado: la model card incluye un enlace de invitacion a RunningHub que puede beneficiar al autor y un enlace de afiliado a 88API; no afectan a la funcionalidad pero conviene tenerlos en cuenta.
- Idioma: la documentacion y las portadas estan en chino; los nombres de los grafos tambien, lo que puede dificultar su identificacion a usuarios no familiarizados.
- Sin garantias de reproducibilidad: los ajustes de sampler son los del episodio y pueden no dar el mismo resultado en versiones distintas de ComfyUI o de los nodos personalizados.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- No hay informacion sobre sesgos, alucinacion o limitaciones de contexto porque no aplica a un artefacto de este tipo.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-273-comfyui-workflows
- Tutorial en YouTube: https://www.youtube.com/watch?v=afMDpUkbO04
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1oUTt6ZEEp/
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-273-comfyui-workflows
- RunningHub (textura): https://www.runninghub.ai/post/2073054397298470914?inviteCode=rh-v1111
- RunningHub (modelo fusionado): https://www.runninghub.ai/post/2073088665571643394?inviteCode=rh-v1111
- RunningHub (motor de muestreo): https://www.runninghub.ai/post/2072998793915965440?inviteCode=rh-v1111
- RunningHub (escalado 4K/6K): https://www.runninghub.ai/post/2073054390679859202?inviteCode=rh-v1111
- RunningHub (bifasico RAW x Turbo): https://www.runninghub.ai/post/2073054429573640194?inviteCode=rh-v1111
- RunningHub (RAW base + Turbo): https://www.runninghub.ai/post/2073054420522332162?inviteCode=rh-v1111
- Civitai (modelo fusionado): https://civitai.com/models/2753672
- Civitai (bifasico RAW/Turbo): https://civitai.com/models/2753689
- Civitai (episodio 273, modelo fusionado): https://civitai.com/models/3051761
- Civitai (episodio 273, escalado 4K/6K): https://civitai.com/models/3051763
- Materiales del creador: https://pan.quark.cn/s/07bdc81784ce?pwd=FpDf#/list/share
