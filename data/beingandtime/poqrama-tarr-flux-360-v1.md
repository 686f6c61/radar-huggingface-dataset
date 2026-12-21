# beingandtime/PoQrama.Tarr.FLUX.360.v1

## Resumen

PoQrama.Tarr.FLUX.360.v1 es un adaptador LoRA para el modelo de generacion de imagenes FLUX.2 Klein Base 4B de Black Forest Labs, desarrollado por Being & Time, LLC. Su proposito concreto es completar entornos de 360 grados parcialmente observados: recibe una imagen equirectangular (ERP) 2:1 con regiones enmascaradas y genera una panoramica completa y coherente en esas zonas.

El adaptador deriva del trabajo previo de nomadoor (FLUX.2 Klein 4B 360 ERP Outpaint LoRA) y anade una fase adicional de entrenamiento de 350 pasos sobre el checkpoint intermedio, alcanzando 600 pasos totales en su plan de entrenamiento. Se publica bajo licencia Apache 2.0 con el repositorio en formato Diffusers y un peso de 0,1 GB, lo que lo hace ligero de integrar sobre el modelo base.

Su relevancia practica esta en el nicho del outpainting esferico: reconstruccion de panoramicas a partir de capturas parciales (bandas horizontales, barridos manuales, multiples vistas), un problema habitual en fotografia 360, reconstruccion de escenas y aplicaciones de memoria episodica externalizada como PoQrr.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre FLUX.2 Klein Base 4B (modelo de difusion de imagenes) |
| Parametros totales | No disponible (peso del adaptador: 0,1 GB en FP32; rank 16, alpha 16) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; resolucion de entrenamiento 1536 x 768) |
| Tipos de cuantizacion | No disponible (entrenamiento en BF16; pesos del adaptador almacenados en FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Diffusers, `load_lora_weights`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 acoplado al modelo base FLUX.2 Klein Base 4B, un modelo de difusion texto-a-imagen de 4.000 millones de parametros de Black Forest Labs. El entrenamiento se realizo en BF16 con optimizador AdamW, tasa de aprendizaje 1e-5, tamano de lote 1 y un scheduler de flow matching. Los pares de entrenamiento usaron imagenes objetivo y de condicionamiento de 1536 x 768.

La fase final de Being & Time partio del checkpoint intermedio de PoQrama en el paso 250 y ejecuto 350 pasos adicionales hasta llegar a 600 pasos de PoQrama. El corpus de entrenamiento incluye HDRI de 360 grados de Poly Haven (CC0), convertidos a equirectangulares como escenas objetivo completas, a partir de las cuales se sintetizaron observaciones parciales para el condicionamiento. Se cubren tres tipos de condicionamiento: Band (capturas controladas con una banda horizontal), Natural (panoramicas manuales simuladas con orientacion y cobertura variables) y Multi (varias vistas reconstruidas en cobertura esferica parcial). Algunos ejemplos incluyen una rendija vertical estrecha para simular interrupciones de captura.

## Capacidades

- Generacion de imagenes equirectangulares 360 (2:1) completas a partir de una condicion parcial.
- Outpainting esferico: rellena regiones no observadas con contenido plausible y continuidad de horizonte y costuras.
- Condicionamiento por mascara mediante color verde puro (RGB 0, 255, 0) para marcar las zonas a completar.
- Image-to-image con preservacion de las regiones observadas (aunque estas pueden variar ligeramente durante la generacion).
- Soporte de tres regimenes de condicionamiento: banda horizontal, captura manual natural y multiples vistas.
- Control mediante prompt de texto en ingles para guiar el contenido generado.
- Integracion con Diffusers mediante `Flux2KleinPipeline` y `load_lora_weights`.

## Casos de uso

- Reconstruccion de panoramicas 360 a partir de capturas parciales: se prepara la imagen ERP con las zonas observadas y las no observadas en verde puro, y el adaptador completa el resto manteniendo el horizonte nivelado y las costuras continuas.
- Fotografia esferica con multiples tomas: para capturas realizadas con movil, se reconstruyen varias vistas en una cobertura esferica parcial y se completa el entorno antes de exportar el tour 360.
- Memoria episodica externalizada (PoQrr): el adaptador da contexto espacial a recuerdos convirtiendo una captura parcial en un globo experiencial completo de 360 grados.
- Entornos virtuales y escenarios para VR: generacion de fondos equirectangulares completos para escenas inmersivas a partir de una referencia parcial.
- Prototipado de contenido panoramico para publicidad o turismo: a partir de una banda horizontal de referencia se obtiene una panoramica completa coherente con el prompt.
- Relleno de huecos en capturas con interrupciones: la rendija vertical simulada en el entrenamiento permite completar zonas faltantes alrededor de un empalme o corte de captura.
- Previsualizacion de escenas para arquitectura o interiorismo: completar un entorno a partir de vistas parciales para evaluar la continuidad espacial antes de un render final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB en FP32; el requisito de VRAM viene determinado por el modelo base FLUX.2 Klein Base 4B, que debe ejecutarse en BF16.
- La model card indica explicitamente que se requiere una GPU CUDA compatible con BF16.
- El modelo base tiene 4.000 millones de parametros; en BF16 son aproximadamente 8 GB solo de pesos, mas las activaciones y el VAE, por lo que se recomienda una GPU de 16 GB o mas (no se proporciona una cifra oficial de VRAM en la informacion disponible).
- GPU recomendadas: no disponible de forma explicita; por tamano del modelo base, encajan GPU de gama alta para workstation o datacenter (A100, H100) y consumer de gama alta (RTX 4090). No hay confirmacion oficial de que quepa en consumer de gama media.
- Opciones de despliegue: Diffusers con `Flux2KleinPipeline` (unica ruta documentada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas de texto, no aplicables a un modelo de difusion de imagenes).
- Latencia y throughput: no disponible. La configuracion de ejemplo usa 50 pasos de inferencia, guidance scale 4.0 y un seed fijo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PoQrama.Tarr.FLUX.360.v1 | LoRA sobre FLUX.2 Klein Base 4B | Adaptador 0,1 GB; base 4B | Entrenado a 1536 x 768 | Apache 2.0 | Hugging Face (beingandtime) |
| nomadoor FLUX.2 Klein 4B 360 ERP Outpaint LoRA | LoRA sobre el mismo base | Adaptador (tamano no disponible) | No disponible | No disponible | Hugging Face (nomadoor), revision fijada 124129f3 |
| FLUX.2 Klein Base 4B | Modelo base de difusion | 4B | No disponible | No disponible | Hugging Face (black-forest-labs) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Fuga de color en el condicionamiento: el modelo puede producir un ligero tinte verdoso en las regiones generadas, especialmente cerca de los limites entre contenido observado y reconstruido, probablemente relacionado con el uso de verde puro (RGB 0, 255, 0) como mascara.
- La calidad depende de la alineacion, la cobertura y la proyeccion de la imagen de condicionamiento; el adaptador asume que la alineacion de camara, la nivelacion, la conversion de proyeccion, la estimacion de cobertura y cualquier reconstruccion multivista ya estan hechas antes de la inferencia.
- Las regiones grandes sin observacion y las coberturas horizontales irregulares son mas dificiles de completar correctamente.
- Los detalles observados y la continuidad de las costuras pueden cambiar durante la generacion, incluso en zonas que estaban presentes en la entrada.
- El conjunto de validacion no establece el rendimiento en cualquier captura de movil o foto arbitraria.
- El modelo esta etiquetado solo para ingles; el prompt de texto debe escribirse en ese idioma.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base FLUX.2 Klein Base 4B tiene su propia licencia que debe verificarse por separado.
- No se han publicado benchmarks ni evaluaciones cuantitativas.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beingandtime/PoQrama.Tarr.FLUX.360.v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Adaptador original de nomadoor: https://huggingface.co/nomadoor/flux-2-klein-4B-360-erp-outpaint-lora/tree/124129f3ebce357c007ffca177d19567246f8bff
- Notas de entrenamiento del adaptador original: https://huggingface.co/nomadoor/flux-2-klein-4B-360-erp-outpaint-lora/blob/124129f3ebce357c007ffca177d19567246f8bff/TRAINING_NOTES.md
- Proyecto PoQrr: https://poqrr.com
- HDRIs de Poly Haven: https://polyhaven.com/hdris
- Licencia de los assets de Poly Haven: https://polyhaven.com/license
