# colinb83/Vidu-S3-Avatar-Pro-NVFP4

## Resumen

Vidu S3 Avatar Pro NVFP4 es una re-cuantizacion de los pesos de los expertos enrutados (routed experts) del modelo Vidu S3 Avatar Pro, un modelo de generacion de video con avatar dirigido por audio de arquitectura Mixture-of-Experts (MoE) con 133B parametros totales, 256 expertos y top-8. El trabajo lo publica el usuario colinb83 sobre el modelo base GensPI/Vidu-S3, y convierte los expertos del MLP de los 28 bloques MoE al formato NVFP4, disenado para los tensor cores de FP4 con escalado por bloques de las GPU NVIDIA Blackwell.

El objetivo es reducir el coste de memoria y acelerar la inferencia del backbone sin reentrenar: solo se sustituyen los pesos de los expertos enrutados, mientras que atencion, MLPs densos, router, embeddings, refiner, VAEs y encoders siguen tomando los del release original. Segun la model card, el paso de backbone baja de 1,63 s/paso (W4A8 de la comunidad) a 0,87 s/paso con estos expertos NVFP4 en una RTX PRO 6000 Blackwell, con un error relativo de capa del 7,6% frente a bf16.

Es relevante porque demuestra una via practica de cuantizacion selectiva de expertos MoE a FP4 en hardware Blackwell, con un formato de pesos documentado de forma completa y un script de conversion incluido, aunque el loader y el kernel usados para las mediciones no son publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (133B, 256 expertos, top-8, 28 bloques MoE); este repo contiene solo los expertos enrutados re-cuantizados |
| Parametros totales | 133B (modelo base Vidu S3 Avatar Pro) |
| Parametros activos | no disponible (top-8 de 256 expertos, sin cifra de parametros activos publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala E4M3 por cada 16 entradas y escala FP32 por matriz de experto); el backbone original se distribuye en W4A8 |
| Idiomas soportados | no disponible |
| Licencia | Vidu S3 Community Model License Agreement (license: other) |
| Formato de pesos | safetensors, un fichero por bloque MoE (`experts-blockNN.safetensors`) mas `experts.index.json` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 133B parametros con 256 expertos y enrutamiento top-8 distribuido en 28 bloques MoE. Cada experto implementa un MLP `fc2(gelu(fc1(x)))` con tamano oculto 1920. Este repositorio no incluye atencion, MLPs densos, router, embeddings, refiner, VAEs ni encoders: solo los pesos de los expertos enrutados (`vidu_blocks.{1..28}.x_mlp.experts`).

No hay entrenamiento, fine-tuning ni destilacion. El proceso parte del export oficial bf16 de Avatar Pro (`avatar-pro/backbone/bf16`), concatena las cuatro slices de tensor-parallel de cada matriz de experto (paso exacto, ya que bf16 no tiene escalas por slice) y re-cuantiza a NVFP4: valores E2M1, una escala E4M3 por cada 16 entradas y una escala FP32 por matriz de experto. La escala de cada bloque de 16 se calcula como `amax/6 × f`, con `f ∈ {1.0, 0.95, …, 0.7}` elegido para minimizar el error cuadratico del bloque. En inferencia, las activaciones se cuantizan a NVFP4 por fila enrutada (E4M3 por 16, FP32 por fila) y ambos operandos pasan por `tl.dot_scaled` (Triton 3.6, sm_120), de modo que la matematica de los expertos es NVFP4 × NVFP4.

## Capacidades

- Generacion de video con avatar dirigido por audio (audio-driven avatar), segun la especializacion del modelo base Vidu S3 Avatar Pro.
- Generacion de video a partir de un ejemplo oficial de 5 segundos en el setup de pruebas descrito.
- Inferencia MoE con enrutamiento top-8 sobre 256 expertos por bloque.
- Cuantizacion selectiva: los expertos enrutados operan en NVFP4 mientras el resto del backbone mantiene su formato original.
- Conversion reproducible mediante el script incluido `tools/quantize_nvfp4_experts.py`.
- No se documentan capacidades de tool calling, agentes, vision general, audio de entrada distinto del driver de avatar ni multilingues mas alla de lo que herede el modelo base.

## Casos de uso

- Despliegue de generacion de video con avatar en GPU Blackwell: el formato NVFP4 aprovecha los tensor cores FP4 de sm_120 y reduce el paso de backbone a 0,87 s/paso en una RTX PRO 6000, adecuado para prototipos interactivos.
- Investigacion en cuantizacion de MoE: sirve como referencia para estudiar el impacto de FP4 por bloques en expertos enrutados, con error de capa medido del 7,6% frente a bf16.
- Optimizacion de memoria en servidores de un solo dispositivo: el backbone reserva 80,8 GiB frente a 85,3 GiB con los expertos W4A8, lo que permite ajustar el despliegue en GPUs de 96 GB.
- Desarrollo de kernels y loaders propios: la tabla de formato es completa, de modo que un equipo puede implementar su propio cargador y GEMM agrupado en NVFP4.
- Evaluacion comparativa de pipelines de video: el ejemplo oficial de 5 s con seed 42 permite reproducir las mediciones de s/paso y comparar configuraciones.
- Base para re-cuantizaciones derivadas: el script de conversion (unos 3 minutos en una RTX PRO 6000) facilita experimentar con otros factores de escala o variantes del backbone.

## Benchmarks y rendimiento

| Medicion (RTX PRO 6000 Blackwell, ejemplo oficial de 5 s, seed 42) | Valor |
|---|---|
| W4A8 de un nodo Comunitario ComfyUI, s/paso (media pasos 1-10) | 1,63 |
| + slices tensor-parallel fusionadas y tiles GEMM mayores, s/paso | 1,08 |
| + expertos NVFP4, s/paso | 0,87 |
| Memoria pico de backbone reservada (NVFP4) | 80,8 GiB |
| Memoria pico de backbone reservada (W4A8) | 85,3 GiB |
| Error relativo de capa de expertos frente a bf16 (bloque 14, 3.096 tokens) | 7,6% |
| Error relativo de capa con W4A8 distribuido | 5,6% |
| Tamano total de los pesos de este repo | 60 GB (frente a 89 GB del backbone W4A8 con capas no-expert) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU Blackwell obligatoria para el camino NVFP4 × NVFP4: el kernel usa `tl.dot_scaled` con Triton 3.6 y sm_120.
- Medido en una RTX PRO 6000 Blackwell con 80,8 GiB de memoria pico de backbone reservada.
- No cabe en GPU de consumo convencional por el tamano del backbone completo (133B); este repo solo aporta 60 GB de expertos y requiere ademas el resto de pesos del release original.
- Motor de inferencia: se necesita uno capaz de cargar estos tensores en lugar de los expertos W4A8 y ejecutar un GEMM agrupado NVFP4; el loader y el kernel usados en las mediciones no son publicos.
- Conversion: el script `tools/quantize_nvfp4_experts.py` tarda unos 3 minutos en una RTX PRO 6000.
- Latencia: 0,87 s/paso de backbone en el setup descrito; con unas 100 filas enrutadas por experto, el GEMM agrupado esta limitado por la lectura de pesos de experto mas que por la matematica FP4, y se espera mayor ganancia a resoluciones mas altas.
- Throughput agregado: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vidu S3 Avatar Pro NVFP4 (este repo) | 133B MoE, solo expertos | no disponible | 0,87 s/paso; error de capa 7,6% | Vidu S3 Community Model License | Hugging Face, pesos NVFP4 |
| Vidu S3 Avatar Pro W4A8 (release original) | 133B MoE | no disponible | 1,63 s/paso en nodo Comunitario; error de capa 5,6% | Vidu S3 Community Model License | Hugging Face, backbone 89 GB |
| Export bf16 Avatar Pro (`avatar-pro/backbone/bf16`) | 133B MoE | no disponible | referencia de precision | Vidu S3 Community Model License | Hugging Face |

No se dispone de datos de otros modelos comparables de generacion de video con avatar en la informacion proporcionada.

## Limitaciones y advertencias

- Solo contiene los expertos enrutados: sin el resto de pesos de GensPI/Vidu-S3 el modelo no es funcional.
- El loader y el kernel usados para las mediciones no son publicos; hay que implementar un motor compatible con el formato documentado.
- Requiere hardware Blackwell (sm_120) y Triton 3.6 para el camino NVFP4; no hay soporte descrito para otras arquitecturas.
- Mayor error de cuantizacion que W4A8: 7,6% frente a 5,6% de error relativo de capa, aunque la comprobacion visual lado a lado no mostro diferencias perceptibles.
- El GEMM agrupado esta limitado por ancho de banda de lectura de pesos con ~100 filas por experto, por lo que la ganancia depende del regimen de resolucion y batch.
- Licencia Vidu S3 Community Model License: aplican terminos territoriales, de uso, atribucion, umbral de ingresos y flow-down a todo receptor; hay que leerla antes de usar los pesos, especialmente en uso comercial.
- Sesgos, riesgo de alucinacion y limitaciones de idioma del modelo base no estan documentados en la informacion disponible.
- Los pesos son un Derivative Model de Vidu S3 y deben distribuirse con el LICENSE y el NOTICE de Shengshu.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/colinb83/Vidu-S3-Avatar-Pro-NVFP4
- Modelo base: https://huggingface.co/GensPI/Vidu-S3
- Script de conversion incluido en el repo: `tools/quantize_nvfp4_experts.py`
- Licencia: `LICENSE` (Vidu S3 Community Model License Agreement) y `NOTICE` de Shengshu, incluidos en el repositorio
