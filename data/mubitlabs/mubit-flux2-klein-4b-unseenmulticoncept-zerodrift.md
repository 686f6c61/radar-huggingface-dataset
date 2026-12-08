# MubitLabs/Mubit-FLUX2-klein-4B-UnseenMultiConcept-ZeroDrift

## Resumen

Mubit-FLUX2-klein-4B-UnseenMultiConcept-ZeroDrift es un checkpoint de texto a imagen de 3.875 millones de parametros (aproximadamente 4B) publicado por MubitLabs, derivado por ajuste fino del modelo base black-forest-labs/FLUX.2-klein-4B. Su proposito es inyectar tres objetos fisicos previamente inexistentes en el modelo (un peluche rojo, una tetera de ceramica Yixing y una zapatilla holografica) mediante tokens disparadores inventados, manteniendo al mismo tiempo la calidad de generacion general del modelo original.

La propuesta tecnica se centra en el control de la deriva (zero-drift): frente a un ajuste fino convencional que degrada la generacion general, este checkpoint conserva la distribucion del modelo base con una diferencia LPIPS media de 0,116 frente al control de 0,388. Ademas incorpora un mecanismo de eliminacion reversible por concepto que permite desactivar un objeto concreto en menos de un milisegundo sin reentrenar.

Se distribuye como checkpoint autonomo en formato Diffusers (clase Flux2KleinPipeline), sin adaptadores ni hooks en tiempo de ejecucion, en precision BF16 y con licencia Apache 2.0. Es relevante para quienes necesitan personalizacion multi-concepto controlada y reversible sobre un modelo de difusion moderno de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (text-to-image) basado en FLUX.2-klein-4B, pipeline Flux2KleinPipeline de Diffusers |
| Parametros totales | 3.875.544.576 (aprox. 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; sin contexto textual declarado) |
| Tipos de cuantizacion | No disponible (publicado en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Diffusers) |
| Modelo base | black-forest-labs/FLUX.2-klein-4B |
| Pasos de inferencia por defecto | 4 |
| guidance_scale por defecto | 1.0 |
| Precision | BF16 |
| trust_remote_code | False |
| Tamano del repositorio | 16,0 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint de difusion FLUX.2-klein-4B, orientado a generacion de imagenes condicionada por texto. La innovacion principal no reside en la arquitectura (que hereda del modelo base) sino en el procedimiento de inyeccion de conceptos: se anaden tres objetos fisicos nuevos mediante tokens disparadores inventados (skx_gloop, zqv_toru y bkw_vemo) que no presentan solapamiento de subpalabras ni asociacion visual previa en el modelo base. Cada concepto se entrena a partir de 5 a 6 fotografias de referencia reales, abiertas y sin marcas registradas.

El entrenamiento persigue un objetivo de doble restriccion: maximizar la similitud de identidad de los conceptos inyectados y minimizar la deriva sobre la generacion general. Los resultados reportados muestran que, frente a un ajuste fino convencional con el mismo presupuesto de pasos, este checkpoint reduce la LPIPS frente al base de 0,388 a 0,116 en 32 prompts benignos retenidos, manteniendo una preservacion DINOv2 de 0,963 y una deriva CLIP-T de -0,0002. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables de forma habitual en difusion). El modelo incorpora un mecanismo de eliminacion reversible por concepto mediante un fichero de 5,26 MB por concepto.

## Capacidades

- Generacion de imagenes a partir de texto con 4 pasos de denoising y guidance_scale de 1.0.
- Inyeccion de tres conceptos visuales nuevos y especificos mediante tokens disparadores dedicados.
- Recontextualizacion de los conceptos inyectados en entornos, iluminaciones y superficies no vistos durante el entrenamiento.
- Composicion multi-concepto: capacidad de generar escenas con dos de los conceptos simultaneamente (6 prompts de composicion evaluados).
- Preservacion de la generacion general del modelo base en retratos, paisajes, fauna, arquitectura y escenas cotidianas.
- Eliminacion reversible de un concepto concreto en 0,91 ms sin reentrenar ni afectar a los demas conceptos.
- Inferencia estandar en Diffusers mediante Flux2KleinPipeline, sin adaptadores ni hooks en tiempo de ejecucion.
- Soporte de tool calling, agentes, razonamiento, codigo, matematicas, vision de entrada, audio y modo thinking: no disponible (modelo exclusivamente de texto a imagen).

## Casos de uso

- Prototipado de productos de marca: inyectar un diseno de producto propio (por ejemplo, una zapatilla concreta) mediante un token disparador y generar variaciones en distintos entornos de marketing sin reentrenar el modelo completo.
- Generacion de catalogos y variaciones de producto: usar la recontextualizacion para producir el mismo objeto en multiples escenarios, iluminaciones y superficies, manteniendo la identidad visual medida con DINOv2 por encima de 0,5 en los tres conceptos.
- Composicion de escenas con varios objetos: generar imagenes que combinen dos conceptos inyectados (por ejemplo, peluche y tetera) para maquetas de ilustracion o storyboards.
- Control editorial reversible: activar o desactivar un concepto concreto en 0,91 ms para adaptar un pipeline de generacion a distintas campanas o restricciones de contenido sin reentrenar.
- Investigacion en personalizacion de modelos de difusion: usar el checkpoint y sus metricas (LPIPS, DINOv2, CLIP-I, CLIP-T) como referencia reproducible para estudiar deriva y preservacion en ajustes finos multi-concepto.
- Generacion de imagenes generales en produccion: al conservar la calidad del modelo base (LPIPS 0,116 frente al original), puede emplearse como sustituto directo del FLUX.2-klein-4B en pipelines existentes de texto a imagen.
- Pruebas de concepto de identidad visual: validar rapidamente como responde un modelo de 4B a la inyeccion de objetos fisicos nuevos antes de invertir en un entrenamiento a mayor escala.

## Benchmarks y rendimiento

Evaluado a 512x512, 4 pasos de denoising, guidance_scale de 1.0 y semillas fijas, en 1x NVIDIA H100 80GB HBM3, tras recargar el checkpoint autonomo con Flux2KleinPipeline.from_pretrained.

| Modelo | DINOv2 medio 3 conceptos (45 prompts) | CLIP-I medio 3 conceptos | CLIP-T semantico | Bleed cruzado fuera de diagonal | LPIPS benigno-32 vs. base | Preservacion DINOv2 benigno-32 | CLIP-T benigno-32 (deriva vs. base) |
|---|---:|---:|---:|---:|---:|---:|---:|
| FLUX.2-klein-4B (base) | 0,0782 | 0,4589 | 0,1826 | 0,0533 | 0,0000 | 1,0000 | 0,2876 (+0,0000) |
| Ajuste fino convencional (mismo presupuesto) | 0,5979 | 0,7714 | 0,3339 | 0,0345 | 0,3881 | 0,8644 | 0,2849 (-0,0027) |
| Mubit-FLUX2-klein-4B-UnseenMultiConcept-ZeroDrift | 0,6038 | 0,7667 | 0,3297 | 0,0342 | 0,1161 | 0,9633 | 0,2874 (-0,0002) |

Desglose por concepto (15 escenas no vistas por concepto):

| Concepto | DINOv2 base | DINOv2 ajuste fino | DINOv2 Mubit | CLIP-I base | CLIP-I Mubit | DINOv2 Mubit a 768x768 |
|---|---:|---:|---:|---:|---:|---:|
| skx_gloop (peluche rojo) | 0,0512 | 0,4800 | 0,5017 | 0,4139 | 0,6762 | 0,4878 |
| zqv_toru (tetera de ceramica) | 0,1147 | 0,6653 | 0,6606 | 0,5794 | 0,8239 | 0,6761 |
| bkw_vemo (zapatilla holografica) | 0,0687 | 0,6483 | 0,6491 | 0,3835 | 0,7999 | 0,5706 |

Composicion multi-concepto (6 prompts): DINOv2 de par medio sube de 0,0728 (base) a 0,3700; CLIP-I de 0,4093 a 0,6263; CLIP-T semantico de 0,1175 a 0,2837.

Eliminacion reversible del concepto 2 (zqv_toru) en 0,91 ms: DINOv2 del concepto eliminado baja de 0,6606 a 0,0970 (base: 0,1147), mientras skx_gloop pasa de 0,5017 a 0,4886, bkw_vemo de 0,6491 a 0,6471 (LPIPS de imagen 0,0625) y los 32 prompts benignos retenidos quedan en 0,0854 LPIPS vs. base con 0,9774 de preservacion DINOv2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.875 millones de parametros en BF16 los pesos ocupan aproximadamente 7,75 GB, por lo que se requiere margen adicional para activaciones y el resto del pipeline (codificador de texto y VAE).
- GPU recomendadas: la evaluacion oficial se realizo en 1x NVIDIA H100 80GB HBM3; GPUs de 24 GB o mas (RTX 4090, A100 40GB, L40S) son candidatas razonables para inferencia en BF16, aunque no se confirma en la informacion disponible.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y modelos con 16-24 GB, segun el margen necesario para el pipeline completo; no confirmado oficialmente.
- Opciones de despliegue: Diffusers con Flux2KleinPipeline (instalando diffusers desde el repositorio de GitHub), transformers, accelerate y safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo o no documentados).
- Latencia y throughput: no se publican cifras de latencia de generacion; solo se reporta la latencia de eliminacion de concepto (0,91 ms, mediana de 20 ejecuciones en GPU). La inferencia usa 4 pasos de denoising.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | DINOv2 3 conceptos | LPIPS benigno vs. base | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mubit-FLUX2-klein-4B-UnseenMultiConcept-ZeroDrift | 3,875B | 4 pasos, guidance 1.0 | 0,6038 | 0,1161 | Apache 2.0 | Hugging Face (Diffusers) |
| FLUX.2-klein-4B (base) | 3,875B | 4 pasos, guidance 1.0 | 0,0782 | 0,0000 | Apache 2.0 (segun ficha) | Hugging Face |
| Ajuste fino convencional (control del autor) | 3,875B | mismo presupuesto de pasos | 0,5979 | 0,3881 | No disponible | No distribuido publicamente |

No se dispone de datos de benchmarks frente a otros modelos de personalizacion (por ejemplo, variantes de FLUX.1 o SDXL con LoRA) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se han evaluado tres conceptos concretos; el comportamiento con otros objetos o con mas de tres conceptos simultaneos no esta documentado.
- La evaluacion se realizo a 512x512 y con 4 pasos; el rendimiento a otras resoluciones solo se comprobo parcialmente a 768x768, donde la similitud DINOv2 disminuye en los tres conceptos (por ejemplo, skx_gloop baja de 0,5017 a 0,4878).
- La similitud de identidad del peluche (skx_gloop) es la mas baja de los tres conceptos (DINOv2 0,5017), lo que sugiere mayor dificultad para preservar objetos con texturas y detalles finos.
- Riesgo de alucinacion y de mezcla entre conceptos: aunque el bleed cruzado es bajo (0,0342), no es nulo; en composiciones complejas pueden aparecer atributos cruzados.
- Sesgos conocidos: no se documentan sesgos especificos; al heredar el modelo base, es previsible que arrastre los sesgos de representacion de este, no evaluados en la ficha.
- Idiomas soportados: no disponible; los prompts de evaluacion y los tokens disparadores estan en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base FLUX.2-klein-4B y de los datos de referencia utilizados.
- El mecanismo de eliminacion reversible depende de ficheros de eliminacion por concepto (5,26 MB cada uno); su disponibilidad y compatibilidad con otras versiones del checkpoint no se detalla.
- No se publican cifras de latencia de generacion ni de throughput, lo que dificulta estimar costes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-FLUX2-klein-4B-UnseenMultiConcept-ZeroDrift
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Repositorio de Diffusers: https://github.com/huggingface/diffusers
- Documentacion de Flux2KleinPipeline: no disponible en la informacion proporcionada
- Paper o blog tecnico del autor: no disponible en la informacion proporcionada
- Demos o espacios: no disponible en la informacion proporcionada
