# lindend/NemoChonk-Nano-95B-A7B-DFlash2-A4g64

## Resumen

NemoChonk-Nano-95B-A7B-DFlash2-A4g64 es un paquete cuantizado en formato MLX (affine 4 bits, group size 64) de un modelo drafter de decodificacion especulativa, derivado de TensorFold/NemoChonk-Nano-95B-A7B-DFlash2 y, en ultima instancia, de mistralai/NemoChonk-Nano-95B-A7B-Preview. Lo publica el usuario lindend dentro del ecosistema del motor de inferencia `sushi-combo` (construido sobre beamivalice/sushi v1.11.1), orientado a Apple Silicon.

El modelo no es un LLM generalista, sino un componente auxiliar de decodificacion especulativa: propone tokens candidatos que luego se verifican estrictamente contra los pesos del modelo objetivo (NemoChonk-Nano-95B-A7B), de modo que la salida final es identica a la del modelo objetivo (greedy bit-exact o rechazo exacto de Leviathan a temperatura mayor que cero). Su relevancia radica en la reduccion de latencia y el aumento de throughput en inferencia local sobre Apple Silicon.

El repositorio ocupa 0,7 GB en disco (711,8 MB, con 47 capas lineales cuantizadas a A4g64 frente a 1.843,4 MB en BF16, una reduccion de 2,59x) y declara 257.504.512 parametros en los metadatos del Hub. La model card reporta mediciones sobre Apple M5 Pro con 64 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer como drafter de decodificacion especulativa (DFlash2); detalles internos no disponibles |
| Parametros totales | 257.504.512 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | A4g64: affine 4 bits, group size 64 (47 capas lineales cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo como un drafter DFlash2 para decodificacion especulativa, empaquetado para el motor Sushi v1.11.1 "Cooler Mistral-5", que incorpora un `DynConv` precompilado de 2x2 taps y un `BayesianSpecController` (E. T. Jaynes, capitulos 2 y 6). No se detallan la arquitectura interna de atencion, el numero de capas ni la composicion de los datos de entrenamiento.

El proposito tecnico del componente es proponer borradores de tokens que se verifican contra el modelo objetivo NemoChonk-Nano-95B-A7B, garantizando salida sin perdida respecto al objetivo (verificacion bit-exacta en greedy y rechazo exacto de Leviathan para temperatura mayor que cero). El empaquetado A4g64 reduce el tamano en disco de 1.843,4 MB (BF16) a 711,8 MB. No consta informacion sobre RLHF, DPO ni dataset de entrenamiento.

## Capacidades

- Decodificacion especulativa: genera tokens borrador para acelerar la inferencia del modelo objetivo NemoChonk-Nano-95B-A7B.
- Verificacion sin perdida: la salida final coincide con la del modelo objetivo (greedy bit-exact o rechazo exacto a temperatura mayor que cero).
- Integracion con el motor Sushi (`sushi-combo`): soporte de `DynConv` precompilado de 2x2 taps y `BayesianSpecController`.
- Aceleracion en Apple Silicon: disenado para MLX y memoria unificada de Apple (mediciones sobre M5 Pro).
- No se documentan capacidades de generacion autonoma, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingue; el modelo actua como componente auxiliar, no como modelo de proposito general.

## Casos de uso

- Servidor de inferencia local en Mac: desplegar `sushi-combo serve` con `--mtp --drafter` apuntando a este paquete para acelerar la generacion del modelo objetivo NemoChonk-Nano-95B-A7B en un Mac con 64 GB de memoria unificada.
- Generacion de prosa tecnica o clinica en local: la model card reporta 69,9 tok/s a temperatura 0,0 frente a 55,0 tok/s sin el drafter, adecuado para asistentes de redaccion que requieren baja latencia sin salida a la nube.
- Generacion de codigo Python en local: 63,8 tok/s a temperatura 0,0 (frente a 55,0) y 58,3 tok/s en modo estocastico (temperatura 1,0, min_p 0,005), util para autocompletado y generacion de scripts en estaciones de trabajo Apple.
- Pipelines de evaluacion y benchmarking: comparar latencia y throughput de decodificacion especulativa con y sin drafter cuantizado sobre el mismo modelo objetivo.
- Prototipado de tecnicas de decodificacion especulativa: el paquete incluye el script de empaquetado `pack_dflash2_a4g64.py`, util para reproducir el flujo de cuantizacion y experimentar con otras configuraciones A4g64.
- Despliegue con presupuesto de memoria acotado: el drafter ocupa 711,8 MB en disco, lo que permite anadir aceleracion especulativa a un servidor local sin un coste de memoria significativo frente a los 54 GB de presupuesto de memoria que sugiere el ejemplo de la model card.

## Benchmarks y rendimiento

Mediciones reportadas en la model card sobre Apple M5 Pro (64 GB) con el modelo objetivo `lindend/NemoChonk-Nano-95B-A7B-Uncensored-Sushi`:

| Metrica | BF16 | A4g64 | Mejora |
|---|---|---|---|
| Latencia del pase drafter | 12,8 ms | 7,6 ms | -40,6% |
| Prosa clinica (T=0,0) | 55,0 tok/s | 69,9 tok/s | +27,1% |
| Codigo Python (T=0,0) | 55,0 tok/s | 63,8 tok/s | +16,0% |
| Codigo estocastico (T=1,0, min_p=0,005) | 50,3 tok/s | 58,3 tok/s | +15,9% |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 711,8 MB en disco para el drafter cuantizado A4g64; la memoria en ejecucion no se especifica. El ejemplo de despliegue usa `--memory-budget-gb 54` para el conjunto modelo objetivo mas drafter.
- GPU recomendadas: Apple Silicon con memoria unificada; las mediciones se realizaron en Apple M5 Pro con 64 GB. No hay datos para GPU NVIDIA.
- Cabe en consumer GPU: no disponible (formato MLX, orientado a Apple Silicon; no se documenta compatibilidad con CUDA).
- Opciones de despliegue: `sushi-combo serve` (motor Sushi v1.11.1) con `--mtp --drafter`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: pase drafter de 7,6 ms; 69,9 tok/s en prosa clinica y 63,8 tok/s en codigo Python a temperatura 0,0 sobre M5 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| lindend/NemoChonk-Nano-95B-A7B-DFlash2-A4g64 | 257,5 M | no disponible | MLX safetensors (A4g64) | apache-2.0 | Drafter cuantizado, 711,8 MB |
| TensorFold/NemoChonk-Nano-95B-A7B-DFlash2 | no disponible | no disponible | no disponible | no disponible | Drafter upstream en BF16 (1.843,4 MB segun la model card) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | no disponible | no disponible | no disponible | no disponible | Modelo base de la cadena |

No se dispone de datos suficientes para comparar rendimiento o contexto con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo es un drafter de decodificacion especulativa, no un LLM autonomo: no debe usarse como modelo generativo independiente.
- Su utilidad depende del motor `sushi-combo` y de un modelo objetivo compatible (NemoChonk-Nano-95B-A7B); fuera de ese ecosistema no se documenta funcionamiento.
- Formato MLX orientado a Apple Silicon; no se documenta compatibilidad con CUDA ni con otros runtimes.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica de forma directa, ya que los borradores se verifican contra el modelo objetivo; la calidad final depende del modelo objetivo.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto reciente y poco validado por la comunidad.
- Las cifras de rendimiento provienen unicamente de la model card del autor y no han sido verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/lindend/NemoChonk-Nano-95B-A7B-DFlash2-A4g64
- Modelo base (drafter upstream): https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Modelo base (preview): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo objetivo usado en las mediciones: https://huggingface.co/lindend/NemoChonk-Nano-95B-A7B-Uncensored-Sushi
- Motor Sushi Combo: https://github.com/lindendoss/sushi-combo
- Motor Sushi (upstream): https://github.com/beamivalice/sushi
- Script de empaquetado: https://github.com/lindendoss/spiky-moe/blob/main/scripts/pack_dflash2_a4g64.py
