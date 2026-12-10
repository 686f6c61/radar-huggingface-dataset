# kilmoretrout/almaGAN-weights

## Resumen

AlmaGAN es un sistema generativo de síntesis facial 3D y horneado (baking) de materiales PBR a 2K, desarrollado por el usuario kilmoretrout. No es un modelo de lenguaje: se compone de un generador GAN con representación de Gaussian Splatting canónica (CGS-GAN) que produce caras 3D alineadas a 512×512, una cabeza de superresolución AdaIN que escala de 512 a 1024 o 2048 píxeles, y un horneador PBR SOMA-X que genera texturas de albedo y normales en espacio tangente a 2K.

El generador CGS-GAN trabaja con un vector latente de dimensión 128 y un espacio W de 512 dimensiones, condicionado por pose de cámara 3D y un vector de expresión facial de cuatro componentes (apertura de boca, anchura de sonrisa, apertura de ojos, altura de cejas). Esto permite generar identidades arbitrarias directamente en pose frontal canónica y expresión neutra, lo que simplifica el pipeline posterior de horneado de texturas.

El modelo es relevante para pipelines de creación de personajes en videojuegos, cine y producción virtual, ya que integra en un solo sistema la generación de geometría facial 3D, la superresolución de albedo y el horneado de materiales PBR con corrección de iluminación mediante armónicos esféricos. Su licencia OpenRAIL-M/OpenRAIL-S con cláusula ShareAlike prohíbe explícitamente usos de vigilancia y reconocimiento facial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN con Gaussian Splatting canónico (CGS-GAN) + cabeza AdaIN de superresolución + horneador PBR SOMA-X |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo generativo de imágenes 3D, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en pytorch, probablemente fp32/bf16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | almagan-openrail-m-sa (OpenRAIL-M / OpenRAIL-S ShareAlike v1.0) |
| Formato de pesos | PyTorch (repo de 0.1 GB) |

## Arquitectura y entrenamiento

El sistema se articula en tres etapas. La primera es CGS-GAN, un generador con `z_dim=128`, `w_dim=512`, `map_depth=4` y `base_ch=128` que produce rejillas de Gaussianas 3D alineadas con los canales `rgb`, `mu_xyz`, `detail_normal_delta`, `roughness_uv`, `specular_uv` y `opacity`. Está condicionado por pose de cámara (`pose_cond=True`) y por un vector de expresión facial invariante a escala de cuatro dimensiones (`expr_cond=True`), lo que permite generar identidades en pose frontal canónica y expresión neutra.

La segunda etapa es una cabeza de superresolución AdaIN (`CGSAdaINSRHead`) que escala de 512 a 1024 o 2048 píxeles. Se entrena a partir del generador `G_ema` congelado, con supervisión L1 sobre fotos reales emparejadas, supervisión multi-escala de alta frecuencia, consistencia de downsample a 512 y un discriminador de parches HR con normalización espectral. Produce tanto albedo superresuelto como `detail_normal_delta` de alta frecuencia en espacio tangente.

La tercera etapa es el horneador PBR SOMA-X a 2K, que aplica alineación TPS de 28 puntos con MediaPipe Tasks (con guarda jacobiana `det(J) >= 0.58`), de-iluminación de albedo mediante armónicos esféricos, sangrado armónico facial hacia fuera en tres etapas (sin erosión hacia dentro), eliminación de duplicado de fosas nasales condicionada por normal 3D, mapeo de normales reorientado (RNM) a tres escalas y ajuste dinámico de globo ocular MakeHuman con borde de párpado. El dataset de entrenamiento es `kilmoretrout/ffhq_cc`, una compilación con anotaciones de pose bajo CC BY-SA 4.0.

## Capacidades

- Generación de geometría facial 3D mediante Gaussian Splatting canónico a 512×512.
- Control de expresión facial mediante vector de cuatro componentes (boca, sonrisa, ojos, cejas).
- Condicionamiento por pose de cámara 3D.
- Superresolución de albedo y normales de 512 a 1024 o 2048 píxeles.
- Horneado de materiales PBR a 2K: albedo, normales en espacio tangente, rugosidad y especular.
- De-iluminación de albedo mediante armónicos esféricos.
- Generación de texturas listas para motores de render con mapas de rugosidad y especular separados.
- Ajuste automático de globo ocular con borde de párpado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Creación de personajes para videojuegos: el sistema genera caras 3D con mapas PBR a 2K listos para importar en motores como Unreal o Unity, eliminando el trabajo manual de modelado y texturizado inicial.
- Producción virtual y cine: generación de identidades faciales en pose canónica que luego se animan con rigs existentes, gracias a la salida de geometría 3D alineada y expresión neutra.
- Previsualización rápida de personajes: con ~0,5-2 s por cara en GPU, se pueden generar variaciones de identidad en bucle para explorar direcciones artísticas.
- Generación de datasets sintéticos de caras 3D: útil para investigación en modelado generativo 3D-aware y horneado de texturas neuronales, siempre que no se destine a entrenar sistemas de reconocimiento facial (prohibido por licencia).
- Arte digital y concept art: creación de retratos 3D con control de expresión y materiales PBR para renderizado final.
- Prototipado de pipelines de horneado: el componente SOMA-X puede usarse para convertir mallas faciales existentes en texturas PBR 2K con de-iluminación por armónicos esféricos.
- Investigación académica en GANs con Gaussian Splatting: el código y los pesos permiten reproducir y extender el entrenamiento de cabezas de superresolución AdaIN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia completa (CGS-GAN 512 + AdaIN SR 1024 + horneado SOMA-X 2K): aproximadamente 1,5 GB en GPU.
- Latencia en GPU: aproximadamente 0,5-2 s por cara.
- Latencia en CPU: aproximadamente 5-8 s por cara.
- Entrenamiento de la cabeza AdaIN SR (512 a 1024): una sola GPU de 24 GB (por ejemplo, RTX 3090) en `bfloat16` con `--grad_checkpoint`.
- Cabe en cualquier GPU de consumo con al menos 2 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: PyTorch nativo; el repo incluye código en https://github.com/kilmoretrout/almaGAN. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia de categoría, existen generadores 3D-aware faciales como EG3D o StyleGAN3 con cabezas de superresolución, pero no se han proporcionado datos de rendimiento ni especificaciones de AlmaGAN frente a ellos, por lo que no se puede establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La diversidad de geometría facial y tonos de piel refleja la distribución del dataset de entrenamiento (`ffhq_cc`), lo que puede introducir sesgos demográficos.
- Semillas extremas pueden mostrar sombreado tenue en la frente cerca de la línea del cabello, mitigado parcialmente por la guarda de sangrado armónico.
- Poses muy no frontales o expresiones con boca abierta fuera de la variedad canónica neutra pueden reducir la precisión de alineación durante el horneado SOMA-X.
- La licencia OpenRAIL-M/OpenRAIL-S con ShareAlike exige que las modificaciones y derivados del software y del modelo se compartan bajo la misma licencia; las salidas creativas generadas quedan libres de ShareAlike.
- El Anexo A de la licencia prohíbe usos de vigilancia masiva o dirigida, seguimiento, elaboración de perfiles, reconocimiento facial, identificación biométrica, reidentificación, generación de datos sintéticos para clasificadores biométricos, síntesis de parecido no consentida, deepfakes engañosos y fraude de identidad.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí existe riesgo de artefactos geométricos o de textura en casos fuera de distribución.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/kilmoretrout/almaGAN-weights
- Repositorio de código: https://github.com/kilmoretrout/almaGAN
- Dataset de entrenamiento: https://huggingface.co/datasets/kilmoretrout/ffhq_cc
- Licencia: https://huggingface.co/kilmoretrout/almaGAN-weights/blob/main/LICENSE
