# AST-1320/Duplicate-F2K

## Resumen

Duplicate-F2K es un repositorio alojado en Hugging Face por el usuario AST-1320 que contiene una copia (duplicado) de los pesos del modelo de generacion de imagenes FLUX.2 [klein] 9B, desarrollado originalmente por Black Forest Labs. No se trata de un modelo nuevo ni de un fine-tuning: la model card indica explicitamente que es un duplicado y que "todos los derechos permanecen con sus creadores originales", ademas de ofrecer su retirada a peticion del titular. El repositorio se creo y actualizo el 8 de diciembre de 2026 y acumula 0 descargas y 0 likes en el momento de la consulta.

El modelo subyacente, FLUX.2 klein 9B, es un modelo de difusion para generacion y edicion de imagenes de 9.000 millones de parametros, etiquetado como "open weights" pero sujeto a una licencia propietaria no comercial. La relevancia de esta ficha es limitada: el interes tecnico reside en el modelo original de Black Forest Labs, mientras que este repositorio es unicamente un espejo de pesos de 557,7 GB sin pipeline declarado ni documentacion tecnica propia.

Es importante senalar la discrepancia de licencias: las etiquetas del repositorio declaran apache-2.0, pero el texto de la model card reproduce la licencia FLUX Non-Commercial (NCL) del modelo base, que prohibe el uso comercial. Cualquier evaluacion debe remitirse al repositorio oficial de Black Forest Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion segun el nombre "flux"; detalles no documentados en el repositorio) |
| Parametros totales | 9B (segun el nombre del modelo base, FLUX.2-klein-9B) |
| Parametros activos | no aplica (no se documenta arquitectura MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 declarada en metadatos; el texto de la model card cita la FLUX Non-Commercial License del modelo base |
| Formato de pesos | no disponible (repo de 557,7 GB, presumiblemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna en el repositorio. Por el nombre del modelo base (FLUX.2-klein-9B) se infiere que se trata de un modelo de difusion de la familia FLUX de Black Forest Labs con 9.000 millones de parametros, pero el repositorio no documenta el tipo de backbone, el esquema de atencion ni el uso de tecnicas como flow matching o destilacion. Tampoco se especifican los datos de entrenamiento, el numero de tokens o imagenes procesadas, ni si hubo etapas de ajuste fino con preferencias humanas.

Al ser un duplicado, no hay entrenamiento adicional atribuible al autor del repositorio. La unica informacion tecnica verificable es el tamano del repositorio (557,7 GB) y la referencia al modelo base. Cualquier detalle sobre innovaciones tecnicas (por ejemplo, destilacion para pocos pasos de muestreo) debe consultarse en la documentacion oficial de FLUX.2 klein de Black Forest Labs, no en este espejo.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image), segun la naturaleza del modelo base FLUX.
- Edicion de imagenes (image-to-image) presumiblemente disponible en la familia FLUX, aunque no confirmado en este repositorio.
- No se documentan capacidades de generacion de texto, razonamiento, codigo ni matematicas: es un modelo de imagen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado personal de generacion de imagenes: el modelo puede ejecutarse localmente para experimentacion creativa sin animo de lucro, conforme a los permisos de uso personal de la licencia NCL.
- Investigacion academica en generacion de imagenes: util para estudiar el comportamiento de la familia FLUX 9B en tareas de sintesis visual, siempre en entornos no comerciales.
- Docencia y formacion: permite ilustrar tecnicas de difusion y evaluacion de modelos generativos en cursos universitarios.
- Replicacion de experimentos: al ser un espejo de pesos, sirve para verificar resultados publicados sobre FLUX.2 klein 9B en entornos aislados.
- Evaluacion comparativa de licencias: caso de estudio sobre la gestion de licencias open weights y la diferencia entre metadatos y terminos reales.
- Archivo y preservacion: mantiene una copia de los pesos ante posibles retiradas del repositorio original, aunque con las limitaciones legales que ello implica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; un modelo de difusion de 9B parametros en precision completa requiere del orden de 18-20 GB solo para los pesos, mas memoria para activaciones, por lo que se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: no documentadas en el repositorio; por tamano, serian adecuadas A100, H100 o RTX 4090.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantizacion o tecnicas de offloading, sin confirmacion oficial.
- Opciones de despliegue: no documentadas; para modelos FLUX se suelen emplear diffusers, ComfyUI o pipelines propios de Black Forest Labs.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Duplicate-F2K (FLUX.2 klein 9B) | 9B | no disponible | NCL (no comercial) segun model card; apache-2.0 en metadatos | Hugging Face (espejo) |
| FLUX.2 klein 9B (original) | 9B | no disponible | FLUX Non-Commercial License | Hugging Face (Black Forest Labs) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia de licencia: los metadatos declaran apache-2.0, pero la model card reproduce la FLUX Non-Commercial License, que prohibe el despliegue comercial, el uso como servicio (MaaS) y cualquier aplicacion que genere ingresos.
- Uso comercial restringido: para uso empresarial es necesario adquirir una licencia Builder o Enterprise de Black Forest Labs.
- Atribucion obligatoria: al redistribuir el modelo o derivados no comerciales debe incluirse un archivo de aviso que atribuya el modelo a Black Forest Labs.
- Repositorio no oficial: es un duplicado creado por un tercero, sin garantias de integridad, actualizacion ni soporte; el autor ofrece retirarlo a peticion.
- Ausencia de documentacion tecnica: no hay informacion sobre arquitectura, cuantizaciones, idiomas ni formato de pesos.
- Riesgo de sesgos y alucinacion visual: no documentado en este repositorio; debe evaluarse en el modelo original.
- Sin pipeline declarado: la integracion en herramientas estandar puede requerir configuracion manual.
- Responsabilidad legal: el mantenedor declina cualquier responsabilidad sobre el contenido generado o el uso indebido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AST-1320/Duplicate-F2K
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- Black Forest Labs (organizacion): https://huggingface.co/black-forest-labs
