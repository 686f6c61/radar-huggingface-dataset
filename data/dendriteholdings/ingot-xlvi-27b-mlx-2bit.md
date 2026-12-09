# dendriteholdings/Ingot-XLVI-27B-MLX-2bit

## Resumen

Ingot-XLVI-27B-MLX-2bit es un modelo de generacion de texto de 27.359.638.768 parametros totales, empaquetado en formato MLX affine de 2 bits para ejecucion en Apple Silicon. Lo publica el usuario `dendriteholdings` como espejo publico de una submission ganadora del subred Bittensor llamado Ingot, un certamen en el que distintos mineros cuantizan un modelo maestro fijo y el validador premia la copia que mas se aproxima a el. El modelo deriva de `prism-ml/Ternary-Bonsai-2-27B-mlx-2bit`, a su vez una variante ternaria de Qwen3.8-27B, y el minero reajusto los pesos no ternarios para acercar la salida al maestro original.

La relevancia del modelo es principalmente metodologica: demuestra que la cuantizacion ternaria extrema (2 bits por peso con escala fp16 y sesgo por bloque de 128 pesos) puede preservar la distribucion del profesor con una divergencia KL de 0.08144 por token de respuesta, ligeramente mejor que la del rey anterior (0.08321) en la misma evaluacion. El repositorio ocupa 8,60 GB, lo que permite servir un modelo de 27B en un Mac Studio con 512 GB de memoria unificada a velocidades de decodificacion de 55-60 tokens por segundo.

No se dispone de informacion sobre licencia, idiomas soportados, composicion del dataset de entrenamiento ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). La model card se centra en la metrica de fidelidad al profesor y en el rendimiento de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, layout `prism_hadamard_qwen35` (derivado de Qwen3.8-27B) |
| Parametros totales | 27.359.638.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 2 bits (codigos ternarios con escala fp16 y sesgo -d por bloque de 128 pesos); 2,25 bits efectivos por peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX affine 2-bit), 8,60 GB en un unico `model.safetensors` |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B construido sobre la familia Qwen3.8-27B y convertido a pesos ternarios mediante el esquema de Prism ML. Cada bloque de 128 pesos conserva sus codigos ternarios y una escala fp16 con sesgo negativo igual a la escala, de modo que cada peso decodifica al mismo valor numerico que usa el kernel GGUF equivalente. La torre de vision, la configuracion, el tokenizer y los vectores de signo de Hadamard provienen del modelo base de Prism ML y no fueron alterados por el certamen.

El proceso de entrenamiento no es un preentrenamiento convencional: se trata de un ajuste fino de cuantizacion realizado por el minero sobre los pesos no ternarios de Ternary Bonsai 2 27B, optimizando la proximidad de la distribucion de siguiente token a la del profesor BF16. La metrica de seleccion fue la divergencia KL ponderada por dominio sobre los tokens de respuesta. No hay informacion disponible sobre volumen de datos, composicion del dataset, ni uso de RLHF o DPO. El repositorio no incluye cabeza de borrador MTP, por lo que la decodificacion especulativa requiere el drafter externo DFlash 2.

## Capacidades

- Generacion de texto conversacional y continuacion de prompts en ingles (idioma inferido de la model card, no confirmado oficialmente).
- Razonamiento de siguiente token fiel al profesor Qwen3.8-27B segun la metrica KL reportada.
- Capacidad de vision heredada de la torre del modelo base de Prism ML (la torre no fue modificada por el minero).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se especifican idiomas.
- Modo thinking: no disponible.
- Decodificacion especulativa mediante drafter externo DFlash 2 (hasta ~73 tok/s en decodificacion greedy y ~90 tok/s en respuestas de codigo).

## Casos de uso

- Inferencia local en Apple Silicon: el modelo cabe en 8,60 GB y se sirve con MTPLX como API compatible con OpenAI, lo que permite desplegar un modelo de 27B en un Mac Studio o MacBook con memoria unificada suficiente sin GPU dedicada.
- Prototipado de asistentes conversacionales: la fidelidad al profesor Qwen3.8-27B (KL de 0.08144) permite usar el modelo como sustituto de bajo coste en entornos de desarrollo donde no se dispone de hardware para el modelo completo en BF16.
- Investigacion en cuantizacion extrema: sirve como referencia reproducible para estudiar el impacto de la cuantizacion ternaria en la distribucion de salida, con la metrica KL y los pesos publicados.
- Evaluacion de pipelines Bittensor: util para replicar el flujo de validacion del subred Ingot, comparando submissions contra el profesor con la misma metrica.
- Generacion de codigo asistida en local: con el drafter DFlash 2 alcanza ~90 tok/s en respuestas de codigo, adecuado para autocompletado en editores sobre hardware Apple.
- Despliegue de bajo consumo energetico: al ejecutarse en memoria unificada de Apple Silicon, reduce el consumo frente a GPUs dedicadas para cargas de inferencia continua.
- Fine-tuning ligero o adaptacion de dominio: al estar en safetensors MLX, permite cargar los pesos y aplicar LoRA sobre la representacion ternaria para tareas especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la divergencia KL frente al profesor BF16:

| Metrica | Este modelo | Rey anterior (misma eval) |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta, ponderada por dominio | 0,08144 | 0,08321 |

Rendimiento de decodificacion medido en Mac Studio M3 Ultra (GPU de 80 nucleos, 512 GB):

| Motor | Modo | Decode tok/s |
|---|---|---|
| MTPLX 2.12 (mlx 0.32) servidor | plain | 55,3 |
| mlx-lm 0.31 con kernels ternarios de MTPLX, in-process | plain | 59,9 |
| DFlash 2 drafter (greedy, single-stream) | especulativo | ~73 (hasta ~90 en codigo) |
| GGUF gemelo en fork Dendrite llama.cpp, mismo Mac | plain | 56,4 |
| GGUF gemelo en RTX PRO 6000 | plain | 137 |

## Requisitos de hardware

- VRAM/memoria unificada: 8,60 GB de pesos en 2,25 bits; con overhead de inferencia se recomienda al menos 12-16 GB de memoria disponible.
- GPU recomendadas: Apple Silicon con memoria unificada (Mac Studio M3 Ultra de 80 nucleos es la referencia medida); el formato MLX no se ejecuta en GPU NVIDIA de forma nativa.
- Cabe en GPU de consumo: si, en Mac con 16 GB o mas de memoria unificada (M1/M2/M3/M4 en configuraciones altas). En GPU NVIDIA consumer no es directamente compatible con MLX; existe el gemelo GGUF para ese caso.
- Opciones de despliegue: MTPLX (`mtplx serve`, API compatible con OpenAI); mlx-lm 0.31 con kernels ternarios de MTPLX en proceso; el gemelo GGUF en el fork Dendrite de llama.cpp.
- Latencia y throughput: 55,3 tok/s en servidor MTPLX y 59,9 tok/s in-process en M3 Ultra; ~73 tok/s con drafter DFlash 2 y ~90 tok/s en codigo; 56,4 tok/s en el gemelo GGUF sobre el mismo Mac y 137 tok/s en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XLVI-27B-MLX-2bit | 27,36B | no disponible | 2 bits ternario (MLX) | no disponible | Hugging Face, MLX |
| Ingot-XLVI-27B-Q2 (gemelo GGUF) | 27,36B | no disponible | 2 bits ternario (GGUF) | no disponible | Hugging Face, llama.cpp fork |
| prism-ml/Ternary-Bonsai-2-27B-mlx-2bit (base) | 27B | no disponible | 2 bits ternario (MLX) | no disponible | Hugging Face, MLX |
| Qwen3.8-27B (profesor, BF16) | 27B | no disponible | BF16 | no disponible | Referencia del certamen |

El modelo se diferencia de su base por el reajuste de pesos no ternarios y de su gemelo GGUF por el formato de empaquetado (MLX affine frente a GGUF). No se dispone de datos de benchmarks que permitan comparar calidad con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 2,25 bits por peso introduce perdida de fidelidad respecto al profesor; la KL reportada de 0,08144 es distinta de cero y se acumula en generaciones largas.
- No se especifica licencia, lo que impide confirmar si el uso comercial esta permitido. Verificar antes de cualquier despliegue en produccion.
- No se documentan idiomas soportados ni sesgos conocidos; la model card esta en ingles y no hay evaluaciones de seguridad.
- El formato `prism_hadamard_qwen35` no lo carga mlx-lm de forma nativa; requiere MTPLX o kernels especificos, lo que limita la portabilidad.
- El repositorio no incluye cabeza MTP: sin el drafter DFlash 2 externo, la decodificacion es de un token por paso y el rendimiento cae a ~55-60 tok/s.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de veracidad ni de codigo.
- El modelo es un espejo de una submission de certamen, sin mantenimiento garantizado ni documentacion de cambios posteriores.
- La torre de vision heredada no ha sido validada por el minero; su comportamiento tras el reajuste de pesos no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XLVI-27B-MLX-2bit
- Gemelo GGUF: https://huggingface.co/dendriteholdings/Ingot-XLVI-27B-Q2
- Modelo base de Prism ML (MLX): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Modelo base de Prism ML (GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Drafter DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2-MLX
- MTPLX (servidor MLX): https://github.com/youssofal/mtplx
- Fork Dendrite de llama.cpp: https://github.com/DendriteLabs/llama.cpp
