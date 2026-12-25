# Drop-by-Drop/gemma-2b-DbyD-35W-3to5

## Resumen

gemma-2b-DbyD-35W-3to5 es un checkpoint cuantizado del modelo google/gemma-2b publicado por el grupo Drop-by-Drop (DbyD), asociado a la investigacion "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks" (ICLR 2027). La particularidad es que un unico fichero de pesos permite ejecutar el modelo a 3, 4 o 5 bits por peso sin recuantizar: las precisiones bajas son prefijos de las altas, de modo que se puede cambiar de bitwidth en tiempo de inferencia con `model.set_bits(n)`.

Se trata de una cuantizacion aditiva con 5 codebooks de 8 bits, grupos de 8 pesos y rotacion Block-Hadamard (bloque de 256 con signos aleatorios), calibrada capa a capa sobre WikiText-2 train (1024 secuencias de 4096 tokens), sin fine-tuning end-to-end. El modelo base tiene 1.765.510.144 parametros (2B) y es util cuando se necesita desplegar el mismo checkpoint en entornos con distinta VRAM disponible, ajustando la precision en caliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base google/gemma-2b) |
| Parametros totales | 1.765.510.144 (2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto de evaluacion) |
| Tipos de cuantizacion | 3, 4 y 5 bits por peso (any-precision, additive codebooks) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (repo 2.3 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Gemma 2B de Google. Sobre esa base, DbyD aplica una cuantizacion aditiva: se combinan 5 codebooks aditivos con codigos de 8 bits sobre grupos de 8 pesos, precedidos de una rotacion Block-Hadamard (bloque de 256, signos aleatorios) que reduce los valores atipicos antes de cuantizar. La calibracion se realiza capa a capa con WikiText-2 train (1024 secuencias de 4096 tokens) y no hay fine-tuning end-to-end.

La innovacion clave es la anidacion de precisiones: el checkpoint almacena hasta 5 bits y las representaciones de 3 y 4 bits son prefijos de la de 5, lo que permite conmutar bitwidth sin recargar pesos. El coste real medido es de 5,02, 4,01 y 3,01 bits por peso para las configuraciones nominales de 5, 4 y 3 bits respectivamente.

## Capacidades

- Generacion de texto autoregresiva en ingles (idiomas soportados no disponibles en la model card).
- Razonamiento basico y respuesta a preguntas, heredados de Gemma 2B.
- Generacion de codigo y tareas de conocimiento general en el rango propio de un modelo de 2B.
- Conmutacion dinamica de precision (3/4/5 bits) en inferencia sin recargar el modelo.
- Compatibilidad con `text-generation-inference` y endpoints de Hugging Face (tag `endpoints_compatible`).
- Integracion con la libreria `transformers` mediante el loader `load_dbyd` del repositorio GitHub.
- No dispone de tool calling, modo thinking, vision ni audio documentados.

## Casos de uso

- Despliegue en GPUs de gama media: cargar el checkpoint a 4 bits para reducir la VRAM a la mitad aproximadamente frente a FP16 y, si la carga concurrente baja, conmutar a 5 bits para mejorar la perplejidad sin reiniciar el proceso.
- Servicios con presupuesto de VRAM variable: en entornos multi-tenant donde la memoria disponible fluctua, `set_bits(3)` permite degradar la calidad de forma controlada en lugar de rechazar peticiones.
- Prototipado de investigacion en cuantizacion: util como referencia reproducible para comparar metodos de cuantizacion multi-bitwidth sobre el mismo modelo base.
- Evaluacion de trade-offs calidad/memoria: el checkpoint ofrece perplejidades medidas en WikiText-2 y C4 para cada bitwidth, lo que permite construir curvas de coste frente a calidad.
- Inferencia en edge o portatiles con GPU consumer: a 3 bits el modelo ocupa aproximadamente 0,7 GB de pesos, viable en GPUs de 4-8 GB de VRAM.
- Pipelines de generacion de texto en lote: la precision de 5 bits mantiene una perplejidad cercana a FP16 (8,50 frente a 8,34 en WikiText-2) con un ahorro de memoria de mas del 60 %.
- Experimentacion academica: base para reproducir los resultados del paper ICLR 2027 sobre codebooks aditivos y rotacion Hadamard.

## Benchmarks y rendimiento

Perplejidad medida por el autor (contexto 4096, valores mas bajos son mejores, una unica ejecucion):

| Configuracion | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 8,34 | 11,57 |
| 5 bits | 5,02 | 8,50 | 11,80 |
| 4 bits | 4,01 | 9,87 | 13,43 |
| 3 bits | 3,01 | 12,23 | 16,18 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos: aproximadamente 1,1 GB a 5 bits, 0,9 GB a 4 bits y 0,7 GB a 3 bits (calculado a partir de los bits/peso medidos y 1,765B parametros); anadir overhead de activaciones y KV cache para contexto 4096.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para 3 bits en contexto corto; 8 GB o mas para 5 bits con contexto completo.
- Cabe en GPU consumer: si, en RTX 3060, RTX 4060, RTX 4070 y superiores; tambien en GPUs de 4 GB con contexto reducido.
- Opciones de despliegue: `transformers` con el loader `load_dbyd` del repositorio GitHub de Drop-by-Drop; compatible con `text-generation-inference` y endpoints de Hugging Face segun los tags del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-2b-DbyD-35W-3to5 | 2B | 4096 | 3/4/5 bits conmutables | gemma | Cuantizacion any-precision, un solo checkpoint |
| google/gemma-2b (FP16) | 2B | 8192 (oficial) | 16 bits | gemma | Modelo base sin cuantizar |
| Gemma 2B cuantizado a 4 bits (p. ej. GPTQ/AWQ) | 2B | 8192 | 4 bits fijos | gemma | Requiere un checkpoint por precision |

La ventaja diferencial frente a cuantizaciones estaticas es la posibilidad de servir varias precisiones desde un unico artefacto; la desventaja es la dependencia de codigo de carga especifico (`load_dbyd`) fuera del flujo estandar de `transformers`.

## Limitaciones y advertencias

- Modelo de 2B parametros: capacidad limitada para razonamiento complejo, matematicas avanzadas y tareas de codigo extensas.
- La perplejidad a 3 bits empeora notablemente frente a FP16 (12,23 frente a 8,34 en WikiText-2), por lo que 3 bits debe reservarse para escenarios con restricciones severas de memoria.
- Los resultados publicados provienen de una unica ejecucion; el propio autor remite al paper para la varianza entre ejecuciones.
- Idiomas soportados no documentados en la model card; no asumir multilingue sin validacion.
- Licencia Gemma Terms of Use: existen restricciones de uso comercial y obligaciones de atribucion que deben revisarse antes de produccion.
- Los pesos han sido modificados por cuantizacion; no son equivalentes bit a bit al modelo original de Google.
- Requiere codigo externo (`hf.dbyd_hf.load_dbyd`) para cargarse; no funciona con `AutoModelForCausalLM.from_pretrained` estandar.
- Riesgo de alucinacion propio de un modelo de 2B, agravado en las configuraciones de 3 y 4 bits.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/gemma-2b-DbyD-35W-3to5
- Modelo base: https://huggingface.co/google/gemma-2b
- Repositorio GitHub del metodo: https://github.com/liza-babaoglu/Drop-by-Drop
- Paper (arXiv): https://arxiv.org/abs/2606.12876
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
