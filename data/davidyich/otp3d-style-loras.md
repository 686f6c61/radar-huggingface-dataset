# Davidyich/otp3d-style-loras

## Resumen

`Davidyich/otp3d-style-loras` es una coleccion de adaptadores LoRA para generacion de imagenes (text-to-image e image-to-image) que transfieren un estilo visual concreto, denominado "OTP 3D", sobre distintos modelos base de difusion. El repositorio es mantenido por Davidyich y reune 206 checkpoints entrenados con Ostris AI Toolkit a partir de 16 ejecuciones de entrenamiento sobre bases como FLUX.2 Dev, FLUX.2 Klein Base 9B, FLUX.3 Klein Base, Ideogram 4 y Z-Image (Base y Turbo) de Tongyi-MAI.

El material no es un modelo con pesos propios, sino un catalogo de adaptadores de rango bajo (ranks 16 y 32) organizados por nivel de complejidad compositiva (S, M y L), cada uno con su palabra de activacion (`otpbase`, `otpbasel`, `otpbasem`, `otpbases`, `otpbaselm`) y sus pasos de entrenamiento documentados. Incluye ademas un archivo adicional de 76 checkpoints recuperados de Civitai y ficheros de manifiesto con sumas SHA-256.

Su relevancia es practica para quien necesite reproducir o adaptar un estilo 3D consistente sobre varios backbones sin reentrenar desde cero, aunque la ausencia de licencia explicita y la falta de benchmarks publicados limitan su uso directo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (rango 16 o 32) sobre modelos de difusion transformer para texto-a-imagen e imagen-a-imagen |
| Parametros totales | No disponible (depende del checkpoint; el repo completo ocupa 40,8 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a modelos de difusion; resolucion de entrenamiento variable: 1024 px y 512 px segun ejecucion) |
| Tipos de cuantizacion | No disponible (ficheros `.safetensors`; tipos de tensor registrados en `manifest.json`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

Cada carpeta contiene LoRAs entrenados con Ostris AI Toolkit sobre un modelo base especifico. Las ejecuciones cubren: FLUX.3 Klein Base image-to-image (rank/alpha 16/16, AdamW, learning rate 0.0001, 108 imagenes apareadas a 1024 px, steps 1500-5000 cada 100); FLUX.3 Klein text-to-image en dos variantes (captions con etiquetas de detalle frente a captions planos, rank/alpha 32/32, 4000 y 5000 pasos); Ideogram 4 en configuraciones L/M/S separadas y una combinada L+M (32-76 imagenes a 512 px, rank/alpha 32/32, 3000-6000 pasos, Differential Guidance 3); FLUX.2 Dev y FLUX.2 Klein Base 9B (rank 16, 2500-5000 pasos, la variante `m2` en A40); y Z-Image Base y Turbo (rank 16 o 32, 3000-5000 pasos, Turbo en A40).

Las etiquetas S, M y L indican complejidad compositiva, no resolucion. El entrenamiento de FLUX.3 Klein image-to-image usa una instruccion fija (`Recreate <ref_image_0> in the OTP 3D style.`) sin palabra de activacion adicional; en los demas casos se emplea la palabra de activacion indicada por carpeta. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El repositorio incluye `manifest.json` con tamanos, checksums SHA-256, pasos, epocas, rangos y tipos de tensor, ademas de un fichero `SHA256SUMS` estandar.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) condicionada por la palabra de activacion de cada LoRA.
- Edicion de imagenes (image-to-image) mediante instrucciones precisas, en el caso de FLUX.3 Klein image-to-image.
- Transferencia de estilo 3D consistente denominado OTP 3D sobre distintos backbones (FLUX, Ideogram, Z-Image).
- Gradacion de complejidad compositiva S/M/L para elegir el adaptador segun la escena.
- Sin soporte de tool calling, razonamiento multimodiano, agentes ni modo thinking.
- Cobertura multilingue limitada al ingles (`en`).
- Compatibilidad con cargadores de LoRA del ecosistema de cada modelo base (requiere el backbone correspondiente, no basta con el adaptador).

## Casos de uso

- Uniformizacion visual de un catalogo de producto: aplicar un LoRA de estilo OTP 3D sobre un backbone FLUX o Z-Image para que todas las imagenes generadas compartan una estetica 3D coherente sin reentrenar.
- Edicion controlada de referencias: usar el LoRA de FLUX.3 Klein image-to-image con la instruccion exacta para recrear una imagen del cliente en el estilo OTP 3D conservando su composicion.
- Prototipado de assets 3D para videojuego o animacion: los niveles S, M y L permiten escoger adaptadores segun la complejidad de la escena (personajes, entornos, composiciones ricas).
- Exploracion de consistencia entre backbones: al existir LoRAs equivalentes para FLUX.2, FLUX.3, Ideogram 4 y Z-Image, se puede comparar cual de los backbones reproduce mejor el estilo antes de fijar uno en produccion.
- Generacion de variaciones con control de detalle: la variante de FLUX.3 con captions `minimal detail`, `moderate detail` y `rich detail` permite ajustar la densidad de detalle en la salida.
- Archivo y auditoria de experimentos: el conjunto de checkpoints intermedios, el `manifest.json` y los checksums permiten reproducir una version concreta del adaptador para entregas o validaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la calidad de la ejecucion combinada `ideogram-lm-1` no se ha clasificado frente a las ejecuciones L y M separadas.

## Requisitos de hardware

- VRAM: no disponible un dato directo para los LoRA (los adaptadores son pequenos). La VRAM efectiva la determina el modelo base; con FLUX.2 Klein 9B o FLUX.3 Klein se suele requerir hardware de gama alta (el autor reporta entrenamientos en A40 y RTX 5090).
- GPU recomendadas: A40 (usada en varias ejecuciones) y RTX 5090 (usadas en FLUX.3 Klein y Ideogram 4).
- Compatibilidad con GPU de consumo: no disponible de forma explicita; los repositorios de los modelos base son los que marcan el minimo.
- Despliegue: segun el backbone que se cargue (cargadores de LoRA del ecosistema de FLUX, Ideogram o Z-Image, y arquitecturas compatibles con ai-toolkit). No aplica llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. El autor no proporciona comparaciones cuantitativas frente a otros LoRA de estilo o frente a los backbones sin adaptador; los unicos backbones referidos son los propios modelos base (FLUX.2 Dev, FLUX.2 Klein Base 9B, FLUX.3 Klein Base, Ideogram 4, Z-Image Base y Turbo).

## Limitaciones y advertencias

- Licencia no disponible: el uso comercial no esta autorizado de forma explicita en la informacion del repositorio.
- Idiomas limitados al ingles en las captions y palabras de activacion.
- Cada LoRA solo funciona con el modelo base emparejado; no hay interoperabilidad entre backbones documentada.
- Los LoRAs estan entrenados con conjuntos muy pequeños (entre 32 y 108 imagenes), lo que limita generalizacion y aumenta el riesgo de sobreajuste al dataset de estilo.
- No existen benchmarks publicados que respalden la calidad subjetiva del estilo OTP 3D.
- Riesgo de alucinacion visual propio de los modelos de difusion al generar composiciones complejas; no se documenta mitigacion.
- Los archivos duplicados por identidad de bytes conservados en el archivo pueden inflar la descarga si no se filtra por fichero concreto.
- El repositorio completo asciende a 40,8 GB; se recomienda descargar solo el checkpoint y carpeta necesarios.
- El paquete no incluye imagenes de ejemplo, datasets de entrenamiento ni estados del optimizador, por lo que la evaluacion visual previa queda a cargo del usuario.
- Los pasos de entrenamiento entre ejecuciones no son homogeneos; mezclar checkpoints de carpetas distintas puede producir inconsistencias de estilo.

## Enlaces

- Hugging Face: https://huggingface.co/Davidyich/otp3d-style-loras
- Ostris AI Toolkit (herramienta de entrenamiento): https://github.com/ostris/ai-toolkit
- Modelos base referenciados: https://huggingface.co/Tongyi-MAI/Z-Image, https://huggingface.co/black-forest-labs/FLUX.2-dev, https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9B, https://huggingface.co/black-forest-labs/flux-3-image-klein-base, https://huggingface.co/ideogram-ai/ideogram-4-fp8
- Manifiesto y sumas de verificacion: `manifest.json` y `SHA256SUMS` dentro del repositorio
- Archivo Civitai recuperado: `civitai/README.md` y `civitai/manifest.json` dentro del repositorio
