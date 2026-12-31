# batteryphil/TripoSG-PRIME-Quant

## Resumen

TripoSG-PRIME-Quant es una cuantización de 4 bits del modelo generativo 3D VAST-AI/TripoSG, publicado por el desarrollador independiente batteryphil bajo licencia Apache 2.0. El modelo base combina un encoder de imagen DINOv2-Large con un 3D Rectified-Flow DiT de 1.5B parámetros para generar mallas 3D watertight (formato `.glb`) a partir de una única imagen de entrada, mediante decodificación basada en campos de distancia con signo (SDF) y marching cubes jerárquico a resolución 256³.

La aportación de esta versión es la compresión extrema de pesos: aplicando la técnica propia PRIME-Quant en modalidad `V3_P4_0` (armónico primo de 4 bits) sobre el 100% de las capas lineales (368/368), reduce el peso en disco de 6.98 GB en FP32 (3.49 GB en BF16) a 0.98 GB, con una huella GPU residente de 1.48 GB y un pico de 2.66 GB durante la decodificación SDF. Esto permite ejecutar la generación 3D completa en GPUs de 4 GB o más, tanto en NVIDIA CUDA como en AMD ROCm, sin extensiones exclusivas de CUDA.

Es relevante ahora porque elimina las dependencias propietarias (diso, spconv, nvdiffrast) mediante un pipeline en PyTorch puro con `skimage.measure.marching_cubes`, y mantiene una paridad de tiempo por malla prácticamente idéntica al modelo BF16 (18.96 s frente a 18.72 s), lo que abre la generación 3D text/image-to-mesh a hardware de consumo y a entornos ROCm.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3D Rectified-Flow DiT (1.5B) + encoder de imagen DINOv2-Large + VAE/SDF con marching cubes jerárquico 256³ |
| Parametros totales | 1.5B (DiT) + ~0.3B (DINOv2-Large); total estimado no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (pipeline image-to-3D; resolución de salida SDF 256³) |
| Tipos de cuantizacion | PRIME-Quant V3_P4_0, 4 bits, 100% de capas lineales (368/368) |
| Idiomas soportados | No disponible (la entrada es una imagen; sin interfaz de texto) |
| Licencia | Apache 2.0 (checkpoints PRIME-Quant y runtime); modelo base TripoSG bajo MIT |
| Formato de pesos | Pesos cuantizados PRIME-Quant en PyTorch (compatible con `diffusers>=0.38`); salida en `.glb` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de VAST-AI/TripoSG: un encoder DINOv2-Large procesa la imagen de entrada y condiciona un DiT de 1.5B parámetros entrenado con flujo rectificado (rectified flow) sobre nubes de puntos/mallas 3D. La generación se materializa mediante decodificación SDF y marching cubes jerárquico a 256³, produciendo mallas watertight. No se proporcionan detalles sobre el número de tokens, composición del dataset ni si el modelo base empleó RLHF/DPO; esa información no está disponible en la documentación publicada.

Sobre la innovación técnica de la cuantización: PRIME-Quant aplica rotaciones de Walsh-Hadamard exactas antes de cuantizar a 4 bits, con tres componentes verificados estadísticamente. (1) En `TripoSGAttnProcessor2_0`, que empaqueta Q/K/V entrelazados por cabeza, se rotan las porciones verdaderas de V por cabeza contra `to_out.0`, logrando 52.5 dB de invarianza BF16 verificada (22.55 dB de media y 21.44 dB de suelo en los 21 bloques del DiT). (2) En DINOv2-Large se aplica una rotación H_64 exacta con 67.1 dB de invarianza y 0.9849 de similitud coseno de embedding end-to-end. (3) El `time_proj` de 4.096 pasos temporales se calibra con PRIMAL sobre [0, 1000] hasta 55.17 dB de SNR de validación. El pipeline `triposg/` se ha parcheado para sustituir `diso` (solo CUDA) por `skimage.measure.marching_cubes` y añadir compatibilidad con `torch.nn.LayerNorm`, funcionando en ROCm y CUDA por igual.

## Capacidades

- Generación de mallas 3D (`.glb`) a partir de una única imagen (image-to-3D), con salida watertight y resolución SDF 256³.
- Producción de geometría de alta densidad: entre 145K y 302K vértices y 290K–605K caras en los activos evaluados.
- Ejecución 100% en GPU sin offload a CPU, con huella estable de 1.48 GB y pico de 2.66 GB.
- Compatibilidad con AMD ROCm y NVIDIA CUDA sin dependencias CUDA-only.
- Integración con `diffusers>=0.38` mediante módulos parcheados de `triposg/`.
- Pipeline autocontenido: `run_triposg_prime.py` gestiona la inferencia sin compilaciones C++ adicionales.
- Reproducibilidad con semilla y control de pasos (`--steps`) y profundidad de octree (`--octree-depth`).
- No soporta tool calling, razonamiento multi-turno ni capacidades de texto/audio: es un pipeline especializado de imagen a malla.

## Casos de uso

- **Prototipado de activos 3D para videojuegos y animación:** a partir de un render o concept art se obtiene una malla watertight en ~19 s, útil para blockouts y assets de fondo. La paridad geométrica verificada (F-Score @0.05 de 99.28%–100% en casco y mech) respalda su uso como primera iteración.
- **Generación 3D en máquinas de consumo:** al caber en GPUs de 4 GB con pico de 2.66 GB, es viable en estaciones de trabajo con RTX 3050/4060 o AMD RX 7600/9060 XT sin requerir A100/H100.
- **Pipelines de impresión 3D:** la salida watertight (mallas cerradas) es directamente apta para rebanado (slicing) en impresión por FDM/SLA, reduciendo el postproceso de reparación de malla.
- **Catalogación y digitalización de producto:** para ecommerce, generar mallas 3D a partir de fotos de producto individuales y mostrarlas en visores AR/WebGL; el modelo de 0.98 GB puede servirse en paralelo en memoria de una misma GPU de 16 GB.
- **Investigación en cuantización de difusión 3D:** el repositorio incluye benchmarks reproducibles (Chamfer, F-Score, normal consistency) y el repositorio de PRIME-Quant para comparar técnicas de cuantización de 4 bits en modelos rectified-flow 3D.
- **Entornos ROCm/AMD:** al eliminar `diso`, `spconv` y `nvdiffrast`, permite montar un servidor de generación 3D sobre GPUs AMD (RX 9060 XT 16 GB, ROCm 7.2) sin stack CUDA.
- **Integración en pipelines de diseño generativo:** encadenado a modelos de texto a imagen (por ejemplo, FLUX.1-schnell PRIME-Quant, usado en las pruebas del autor) para obtener un flujo texto→imagen→malla completamente offline en una sola estación.

## Benchmarks y rendimiento

Resultados medidos en AMD RX 9060 XT 16 GB con ROCm 7.2, pipeline FLUX.1-schnell PRIME-Quant → TripoSG 3D `.glb`, 30 pasos, CFG 7.0, marching cubes jerárquico 256³.

| Metrica | BF16 Teacher | PRIME-Quant (100% V3_P4_0) |
|---|---:|---:|
| Peso en disco (DINOv2 + 1.5B DiT) | 6.98 GB FP32 / 3.49 GB BF16 | 0.98 GB (174.7 MB DINOv2 + 810.8 MB DiT) |
| Capas lineales cuantizadas | 0 / 368 | 368 / 368 (100%) |
| VRAM residente total (inc. VAE SDF) | 3,865.3 MB | 1,478.7 MB |
| Pico VRAM PyTorch (decode SDF 256³) | 5,047.8 MB | 2,661.4 MB |
| Tiempo medio por malla `.glb` | 18.72 s | 18.96 s (~1.0× paridad) |

Paridad geométrica por activo (20,000 puntos de superficie muestreados frente al BF16 teacher):

| Activo | Chamfer-L1 | F-Score @0.02 | F-Score @0.05 | Normal consistency | Watertight |
|---|---:|---:|---:|---:|:---:|
| 01_knight_helmet (268K verts / 536K caras) | 0.00869 | 92.35% | 99.28% | 0.8334 | Sí |
| 02_scifi_mech (302K verts / 605K caras) | 0.01235 | 86.66% | 100.00% | 0.7798 | Sí |
| 03_treasure_chest (145K verts / 290K caras) | 0.04488* | 27.45%* | 57.02%* | 0.7026 | Sí |

*El autor indica que en el cofre BF16 generó un faldón de sombra adicional junto a la base y PRIME-Quant produjo una malla más limpia, sesgando la Chamfer frente al teacher.

Invarianza de cuantización verificada: 52.5 dB en atención Q/K/V (22.55 dB media, 21.44 dB suelo en 21 bloques), 67.1 dB en DINOv2-Large (coseno de embedding 0.9849), 55.17 dB en `time_proj` con 4.096 pasos.

## Requisitos de hardware

- **VRAM residente:** 1.48 GB (con VAE SDF incluido); pico de 2.66 GB durante la decodificación 256³.
- **GPU mínima:** cualquier GPU con al menos 4 GB de VRAM, en NVIDIA CUDA o AMD ROCm. Validado en AMD RX 9060 XT 16 GB (ROCm 7.2).
- **GPU recomendadas para producción:** RTX 4090, RTX A6000, L40S, H100 o AMD MI250X/MI300X por margen de paralelización y servido concurrente; el modelo en sí no exige tarjetas de datacenter.
- **Consumer GPU:** sí cabe holgadamente en tarjetas con 4–8 GB (RTX 3050/3060/4060, RX 7600/9060 XT).
- **Despliegue:** pipeline autocontenido `run_triposg_prime.py` en PyTorch; no requiere `diso`, `spconv` ni `nvdiffrast`, y es compatible con ROCm y CUDA. El encoder text-to-image usado en las pruebas fue FLUX.1-schnell PRIME-Quant; la integración con vLLM, llama.cpp u Ollama no aplica a un pipeline de generación 3D. Compatible con `diffusers>=0.38`.
- **Latencia/throughput medidos:** ~18.96 s por malla `.glb` end-to-end en RX 9060 XT 16 GB (incluyendo el paso de texto a imagen), equivalente al BF16 teacher en 18.72 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disco (pesos) | Paridad de calidad | Disponibilidad |
|---|---|---|---|---|---|---|
| **TripoSG-PRIME-Quant** (este) | 1.5B DiT + DINOv2-Large | Imagen → `.glb` SDF 256³ | Apache 2.0 (base MIT) | 0.98 GB | Referencia (paridad con BF16, ver F-Scores) | HF; 65 descargas, 0 likes |
| VAST-AI/TripoSG (base, BF16) | 1.5B DiT + DINOv2-Large | Imagen → `.glb` SDF 256³ | MIT | 3.49 GB BF16 / 6.98 GB FP32 | Teacher de referencia | HF, modelo oficial |
| TripoSR (VAST-AI, referencia histórica) | ~0.5B | Imagen → malla por triplane | MIT | No disponible en esta ficha | No disponible en esta ficha | HF |

La comparación detallada con TripoSR u otros modelos image-to-3D no está disponible en la información proporcionada; solo se dispone de la comparación intrínseca BF16 teacher frente a PRIME-Quant.

## Limitaciones y advertencias

- **Modelo base laxo en número de benchmarks externos:** no están disponibles resultados MMLU, HumanEval ni otros benchmarks estándar; la evaluación se limita a paridad geométrica (Chamfer, F-Score, normal consistency) frente al teacher BF16.
- **Dependencia del pipeline de entrada:** todos los activos de prueba provienen de FLUX.1-schnell PRIME-Quant; el comportamiento con imágenes reales fotográficas no está validado en la información disponible.
- **Variabilidad geométrica del teacher:** en el cofre, el BF16 generó una geometría "sucia" (faldón de sombra) que PRIME-Quant no reprodujo; las métricas frente al teacher pueden penalizar cuantizaciones que realmente generan geometría más limpia.
- **Idiomas y modalidad:** el modelo no acepta texto como entrada; las etiquetas de idioma aparecen como "no disponibles". Para prompts textuales hace falta un modelo text-to-image adicional.
- **Licencias hardware:** el modelo funciona en ROCm y CUDA, pero depende de `skimage.measure.marching_cubes` (scikit-image, BSD) para el postproceso de malla, no de librerías propietarias.
- **Riesgo de alucinación geométrica:** como modelo generativo, puede producir topología incoherente o artefactos con imágenes fuera de distribución; el autor no reporta tasa de fallos.
- **Licencia:** Apache 2.0 para los checkpoints PRIME-Quant y-runtime; el código `triposg/` subyacente mantiene la licencia MIT del upstream. Uso comercial permitido en ambos casos, con atribución requerida (Copyright 2026 Philip Bartsch y VAST-AI Research).
- **Adopción muy baja:** 65 descargas y 0 likes en el momento de la consulta; no hay validación por la comunidad más allá de los tres activos publicados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/batteryphil/TripoSG-PRIME-Quant
- Modelo base: https://huggingface.co/VAST-AI/TripoSG
- Repositorio PRIME-Quant: https://github.com/batteryphil/PRIME-Quant
- Documentación diffusers (uso con `TripoSGPipeline`): https://huggingface.co/docs/diffusers/index
