# joshuaswarren/SelfForge-12B-Dense

## Resumen

SelfForge-12B-Dense (Gen-8.2) es un adaptador LoRA publicado por el usuario joshuaswarren sobre el modelo base google/gemma-4-12B-it, fijado a la revision `43c9d014b231474fa7212dbb48a762566c2b255d`. No es un modelo independiente: es un conjunto de pesos PEFT (rango 16, alpha 32, aplicados sobre 24 proyecciones de atencion) que debe cargarse encima del modelo base en BF16. Su orientacion principal es la generacion de codigo y tareas de optimizacion de codigo, evaluadas con un banco propio denominado Combined-157.

El autor reporta 133/157 en la evaluacion CUDA con NVIDIA RTX PRO 6000 (BF16, SDPA), desglosado en 5/5 en tareas generales, 50/50 en el canario de codigo, 47/60 en OptBench-v4 y 31/42 en OptBench-v5h; la puntuacion de primer intento fue 102/157 y la de intentos con reparacion asistida por verificador, 133/157. Tambien reporta una comprobacion separada en Apple Silicon con 48/50 en el canario de codigo y 0/53 de fugas de prefijo, fuera del total CUDA.

El interes de esta ficha es limitado pero concreto: se publica el 29 de diciembre de 2026, tiene 0 descargas y 0 likes, y el repositorio pesa 0,0 GB, lo que es coherente con un adaptador LoRA y no con pesos completos. La licencia declarada es Apache 2.0, aunque conviene tener en cuenta que el modelo base pertenece a Google y sus propios terminos pueden aplicar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4) con adaptador LoRA (PEFT); rango 16, alpha 32, 24 proyecciones de atencion |
| Parametros totales | No disponible (tamano del adaptador no indicado; el modelo base se denomina 12B en la nomenclatura del repositorio, sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion usa limites de 256, 1024 y 1536 tokens por tarea, no la ventana del modelo) |
| Tipos de cuantizacion | No disponible; se publica adaptador PEFT en safetensors, adaptador LoRA en GGUF F16 y adaptador MLX-LM; la evaluacion reportada es en BF16 |
| Idiomas soportados | Ingles (tag `language: en`) |
| Licencia | Apache 2.0 (declarada en el repositorio del adaptador) |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors` + `adapter_config.json`), GGUF LoRA F16, MLX-LM LoRA |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-12B-it, un modelo de arquitectura transformer densa (no Mixture of Experts). El adaptador LoRA tiene rango 16 y alpha 32 y modifica 24 proyecciones de atencion del modelo base. Los archivos se organizan en la carpeta `gen8.2` del repositorio, con el adaptador PEFT tambien en la raiz, un adaptador LoRA en formato GGUF F16 pensado para usarse con `--lora` junto a un GGUF compatible del modelo base sin adaptar, y un adaptador para MLX-LM que requiere seleccion completa de rutas de modulo.

No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El autor advierte que los pesos fusionados antiguos, si estan presentes en el repositorio, no contienen Gen-8.2, y que los adaptadores convertidos (GGUF y MLX) no se evaluaron por separado: la puntuacion de 133/157 corresponde al adaptador PEFT en BF16 sobre CUDA. El hash SHA-256 de los pesos del adaptador es `2d836286be8bd4d7ba3adbb8cdad066e7fb94daa78ba987aee9651b49bc5a26f`.

El entrenamiento y la evaluacion se enmarcan en un proceso que el autor llama SelfForge, con una suite de tareas de codigo y optimizacion (OptBench-v4 y OptBench-v5h) y verificadores aislados para los kernel generados. Las tareas fallidas de kernel reciben un intento de reparacion con retroalimentacion del verificador, y la puntuacion final cuenta cada tarea una sola vez.

## Capacidades

- Generacion de texto en ingles con el modelo base Gemma 4.
- Generacion de codigo: el autor reporta 50/50 en su canario de codigo en CUDA y 48/50 en Apple Silicon.
- Tareas de optimizacion de codigo: 47/60 en OptBench-v4 y 31/42 en OptBench-v5h.
- Tareas generales: 5/5 en el conjunto general de la evaluacion Combined-157.
- Generacion de kernels CUDA con reparacion asistida por verificador: 133/157 tras un intento de reparacion en las tareas de kernel fallidas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun el tag del repositorio.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de kernels CUDA en un pipeline de investigacion: el adaptador esta orientado a tareas de codigo de bajo nivel y el autor recomienda ejecutar los kernels generados en un worker CUDA aislado y desechable sin credenciales, con verificadores separados. Es adecuado porque la evaluacion reportada se centra precisamente en ese escenario.
- Reparacion automatica de codigo con retroalimentacion de verificador: la puntuacion pasa de 102/157 en primer intento a 133/157 con un intento de reparacion, lo que sugiere que el adaptador puede usarse en bucles de generate-verify-repair sobre pruebas automatizadas.
- Evaluacion comparativa de adaptadores LoRA sobre Gemma 4: el repositorio incluye un recibo de evaluacion (`gen8.2/eval_receipt.json`) con 157 veredictos y un script de reproduccion, util para replicar la medicion y comparar con otros adaptadores del mismo modelo base.
- Prototipado en Apple Silicon: se publica un adaptador MLX-LM que el autor evaluo por separado con 48/50 en el canario de codigo y 0/53 de fugas de prefijo, adecuado para desarrollo local en Mac sin GPU NVIDIA.
- Despliegue ligero con llama.cpp y LoRA en GGUF: el adaptador F16 en formato GGUF permite aplicar el ajuste sobre un GGUF del modelo base sin adaptar, sin necesidad de fusionar pesos ni mantener dos copias completas del modelo.
- Ajuste fino de tareas de codigo sobre un modelo base ya alineado: al ser un LoRA de rango 16 sobre 24 proyecciones de atencion, puede integrarse en flujos PEFT sobre el modelo base fijado a la revision indicada, con un coste de almacenamiento minimo (repositorio de 0,0 GB).

## Benchmarks y rendimiento

Los datos disponibles son los publicados por el autor en la model card. Corresponden al adaptador PEFT en BF16 con SDPA sobre una NVIDIA RTX PRO 6000, con un unico intento greedy en tareas generales y de codigo, y un intento de reparacion con retroalimentacion del verificador en las tareas de kernel fallidas.

| Conjunto | Resultado | Notas |
|---|---:|---|
| General | 5/5 | Un intento greedy |
| Coding canary | 50/50 | Un intento greedy |
| OptBench-v4 | 47/60 | Limite de 1024 tokens |
| OptBench-v5h | 31/42 | Limite de 1536 tokens |
| Total primer intento | 102/157 | Combined-157 |
| Total con reparaciones | 133/157 | Una reparacion por tarea de kernel fallida |
| Coding canary en Apple Silicon | 48/50 | Comprobacion separada, fuera del total CUDA; 0/53 fugas de prefijo |

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones publicadas con otros adaptadores o modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El autor advierte que el recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM. La evaluacion reportada se ejecuto en BF16 sobre una NVIDIA RTX PRO 6000, lo que da una referencia de gama profesional.
- GPU recomendadas: NVIDIA RTX PRO 6000 (configuracion usada para la medicion reportada). Otras GPU no estan documentadas en la informacion disponible.
- Compatibilidad con GPU de consumo: no disponible. No se indica si el modelo base y el adaptador caben en tarjetas como RTX 4090.
- Despliegue: PEFT con Transformers y PyTorch (versiones reportadas: PyTorch 2.11.0+cu128, Transformers 5.27.1, PEFT 0.22.0); llama.cpp con adaptador LoRA GGUF F16 sobre un GGUF del modelo base sin adaptar; MLX-LM en Apple Silicon con seleccion completa de rutas de modulo. vLLM, Ollama y TGI no aparecen en la informacion disponible.
- Latencia y throughput: no disponibles. El autor solo indica que los tiempos en CUDA pueden variar y que la evaluacion usa lotes de tamano 6 en el script de reproduccion.
- Entorno de evaluacion: requiere el entorno original del runner Combined-157 (`run_colab_surgical_fa`, `runner` y verificadores aislados en `PYTHONPATH`), que no se incluye con el adaptador; ademas, recomienda un worker CUDA aislado y desechable sin credenciales para los kernels generados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| SelfForge-12B-Dense (Gen-8.2) | Adaptador LoRA sobre Gemma 4 12B | No disponible (adaptador; base denominada 12B sin verificar) | No disponible | Apache 2.0 (adaptador) | 133/157 en Combined-157 segun el autor; 0 descargas y 0 likes |
| google/gemma-4-12B-it | Modelo base denso | No disponible en la informacion | No disponible | Segun el modelo base; no disponible en esta ficha | Requerido con la revision `43c9d014b231474fa7212dbb48a762566c2b255d`; su licencia propia debe revisarse |
| Otros adaptadores LoRA para generacion de codigo | No disponible | No disponible | No disponible | No disponible | No se encontraron comparativas publicadas en la informacion disponible |

No se dispone de datos para comparar con alternativas de la misma categoria mas alla del propio modelo base.

## Limitaciones y advertencias

- El repositorio contiene un adaptador LoRA, no un modelo independiente. Debe aplicarse exactamente uno de los adaptadores publicados sobre el modelo base; no se pueden combinar.
- La revision del modelo base es obligatoria: `google/gemma-4-12B-it` en `43c9d014b231474fa7212dbb48a762566c2b255d`. El autor indica que los pesos fusionados antiguos, si existen, no contienen Gen-8.2.
- Solo se evaluo el adaptador PEFT en BF16 y CUDA. Los adaptadores GGUF y MLX no se evaluaron por separado, por lo que su rendimiento no esta verificado.
- La puntuacion de 133/157 incluye un intento de reparacion con retroalimentacion del verificador en las tareas de kernel fallidas; la de primer intento es 102/157. Comparar solo la cifra final con otros modelos sobrestima el rendimiento en un unico intento.
- Las tareas de la evaluacion usan limites de 256, 1024 y 1536 tokens por tarea, no la ventana completa del modelo.
- La comprobacion en Apple Silicon (48/50 en el canario de codigo, 0/53 de fugas de prefijo) es separada y no forma parte del total CUDA.
- El modelo esta etiquetado solo en ingles; no hay evidencia de soporte multilingue.
- La evaluacion es una suite propia del autor (Combined-157, OptBench-v4, OptBench-v5h) sin resultados en benchmarks estandar; no se dispone de comparaciones independientes.
- El recepto de evaluacion y el entorno de reproduccion no se incluyen con el adaptador, lo que limita la reproducibilidad por terceros.
- El adaptador se publica con licencia Apache 2.0, pero el modelo base pertenece a Google y puede estar sujeto a terminos adicionales. Debe revisarse la licencia del modelo base antes de uso comercial.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada, aunque el modelo base es un modelo generativo de lenguaje y, por tanto, sujeto a ese riesgo.
- Estadisticas del repositorio: 0 descargas, 0 likes, creado y actualizado el 29 de diciembre de 2026, tamano 0,0 GB. No hay evidencia de uso en produccion ni de revision comunitaria.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para estimar requisitos de memoria.

## Enlaces

- Repositorio del modelo: https://huggingface.co/joshuaswarren/SelfForge-12B-Dense
- Modelo base: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231474fa7212dbb48a762566c2b255d
- Carpeta del adaptador PEFT Gen-8.2: https://huggingface.co/joshuaswarren/SelfForge-12B-Dense/tree/main/gen8.2
- Adaptador MLX-LM: https://huggingface.co/joshuaswarren/SelfForge-12B-Dense/tree/main/gen8.2/mlx
- Dataset OptBench-v4: https://huggingface.co/datasets/joshuaswarren/OptBench-v4
- Toolkit de scripts: https://github.com/joshuaswarren/SelfForge-Toolkit/tree/bb781596d77d764c16437de3455c526fb2ab223d/scripts
- Script OptBench-v5h: https://github.com/joshuaswarren/SelfForge-Toolkit/blob/bb781596d77d764c16437de3455c526fb2ab223d/scripts/optbench_v5h.py
