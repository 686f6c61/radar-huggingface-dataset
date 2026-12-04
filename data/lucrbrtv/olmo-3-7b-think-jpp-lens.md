# lucrbrtv/Olmo-3-7B-Think-jpp-lens

## Resumen

Olmo-3-7B-Think-jpp-lens es un artefacto de interpretabilidad, no un modelo de lenguaje generativo. Se trata de una lente J++ (Jacobian++ lens) ajustada sobre el checkpoint allenai/Olmo-3-7B-Think, un transformer de 7.000 millones de parametros desarrollado por el Allen Institute for AI (AI2). La lente permite proyectar el estado residual de cualquier capa intermedia directamente al espacio de logits finales, de modo que un investigador puede leer que conceptos "ve" el modelo en cada punto de su computacion interna.

El autor, lucrbrtv, publica un mapa lineal de 4096 x 4096 por cada una de las 31 capas de origen (0 a 30), cada uno entrenado para aproximar la transformacion del residual tras ese bloque hasta el residual tras el bloque 31, antes de la normalizacion final. La innovacion frente a una lente jacobiana plana (J-lens) es el filtrado J++: se combinan ocho expertos jacobianos mediante pesos aprendidos y un surrogate pass@10, lo que mejora la recuperacion de conceptos intermedios en tareas de multi-salto, multilingue y errores tipograficos.

Es relevante porque el ecosistema de lentes para la familia Olmo 3 es aun escaso y este trabajo publica tanto los pesos en formato nativo (`workspace_lens`) como en el formato compatible con Neuronpedia, ademas de los scripts de evaluacion y del ajuste reproducible sobre una sola B200. No obstante, se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente jacobiana lineal (mapa 4096 x 4096 por capa) sobre transformer Olmo-3-7B-Think |
| Parametros totales | 31 mapas de 4096 x 4096 en fp16 (1,0 GB) y fp32 (2,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica a la lente; heredada del modelo base (no disponible) |
| Tipos de cuantizacion | fp16 (formato Neuronpedia) y fp32 (formato nativo `workspace_lens`) |
| Idiomas soportados | No disponible (evaluacion multilingue sobre el split held-out:0) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (PyTorch), layout `{"J": {layer: fp16 [4096, 4096]}, ...}` y nativo `workspace_lens` |

## Arquitectura y entrenamiento

La lente es un conjunto de 31 matrices lineales de 4096 x 4096, una por capa de origen (0 a 30). Cada matriz `J[layer]` transforma el estado residual tras el bloque `layer` en una estimacion del residual tras el bloque 31, antes de la RMSNorm final. Aplicando despues `lm_head` y `model.norm` se obtienen logits interpretables en el vocabulario del modelo base. Para vectores de direccion (steering vectors, diferencias de medias, salidas de neuronas MLP) basta con multiplicar por `model.norm.weight` antes de `lm_head.weight`, ya que la RMSNorm solo reescala.

El ajuste sigue la receta J++ del repositorio safety-research/jpp_lens (commit d7efc0de), sin parches, con torch 2.11.0 y transformers 5.14.1 (posterior al fix de RoPE de Olmo 3 en 5.13). El pipeline tiene cuatro etapas: un router con 256 prompts de WikiText-103 de 128 tokens (saltando las 16 primeras posiciones, PCA a 64 dimensiones, 8 clusters k-means, semilla 0); un shard unico con esos mismos 256 prompts, reglas LRP `rlens`, 16 filas jacobianas por pasada y bloque objetivo 31; una fusion de 8 expertos con al menos 50 posiciones retenidas por experto; y pesos de experto con los valores por defecto de la receta (surrogate pass@10, top 3, 200 pasos) sobre `fit:0`, el 20 % de los items. El ajuste se ejecuto en una NVIDIA B200 en Modal: 73 minutos el shard y 87 minutos el trabajo completo.

Frente a la receta publicada, que usa 64 prompts, este ajuste emplea 256, lo que amplia la distribucion de calibracion. El error relativo de Frobenius maximo introducido por el cast a fp16 es de 2,4e-4.

## Capacidades

- Lectura de conceptos intermedios: dado un vector residual `h` tras la capa `layer`, la lente produce logits que indican que tokens del vocabulario son candidatos a materializarse en la salida final.
- Analisis de direcciones: permite puntuar direcciones arbitrarias (steering vectors, diferencias de medias, salidas de neuronas MLP) segun su alineacion con tokens del vocabulario.
- Evaluacion multi-salto: recupera el token intermedio en cadenas de razonamiento con mayor frecuencia que la J-lens plana y que el logit lens.
- Soporte multilingue: evaluada sobre el split multilingue de las readout evals (331 pares).
- Deteccion de errores tipograficos: rendimiento destacado en la eval `typo` (96,1 % de recall@10).
- Compatibilidad con el ecosistema `workspace_lens`: `workspace_lens.utils.load_lens_file` lee ambos formatos.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes, y no debe usarse como sustituto del modelo base.

## Casos de uso

- Investigacion de mecanismos internos: aplicar la lente a activaciones de Olmo-3-7B-Think en tareas de razonamiento para identificar en que capa emerge un concepto antes de aparecer en la salida, sustituyendo al logit lens con una proyeccion mas fiel.
- Auditoria de seguridad y alineamiento: proyectar direcciones de activacion sospechosas (por ejemplo, diferencias entre prompts benignos y maliciosos) para ver que tokens del vocabulario amplifican, y detectar sesgos latentes antes de que se materialicen.
- Analisis de steering vectors: dado un vector de control entrenado para modular el comportamiento del modelo, usar la lente para inspeccionar que conceptos activa y validar que la direccion es semanticamente coherente.
- Depuracion de errores tipograficos y multilingues: la eval `typo` con 96,1 % de recall@10 sugiere que la lente es util para diagnosticar por que el modelo falla en entradas con erratas o en idiomas distintos del ingles.
- Estudio de neuronas MLP: proyectar la salida de una neurona concreta para caracterizar su funcion semantica, ya que la lente admite vectores de direccion ademas de activaciones completas.
- Reproduccion y extension de la receta J++: el autor publica los scripts de ajuste, los CSV de evaluacion y los pesos por experto, lo que permite reajustar la lente sobre otros checkpoints de la familia Olmo 3 o sobre dominios especificos.
- Comparacion entre checkpoints: junto con la J-lens de mhough y la J++ del hermano Instruct (danorel), permite estudiar como cambia la representacion interna entre la version Think y la Instruct.

## Benchmarks y rendimiento

Recall@10 sobre el split held-out:0 de las readout evals J++ (394 items, 647 pares item-intermedio). Un par cuenta como encontrado si el token intermedio esta entre los top 10 de la lente en alguna capa evaluada. Ponderado por pares; macro es la media no ponderada de las cinco evals. Tokens sin letra ni digito excluidos del ranking.

| Eval | Pares | J++ (esta lente) | J-lens (mhough) | R-lens agrupada | Logit lens |
|---|---|---|---|---|---|
| multihop | 83 | 57,8 % | 43,4 % | 44,6 % | 37,3 % |
| multilingual | 331 | 42,6 % | 37,2 % | 36,3 % | 36,9 % |
| typo | 77 | 96,1 % | 68,8 % | 79,2 % | 45,5 % |
| association | 77 | 5,2 % | 1,3 % | 1,3 % | 1,3 % |
| poetry | 79 | 6,3 % | 1,3 % | 1,3 % | 2,5 % |
| **macro** | | **41,6 %** | 30,4 % | 32,5 % | 24,7 % |

En las 11 capas donde existe la J-lens plana publicada (0, 3, ..., 30). En las 31 capas (la J-lens no tiene valor aqui): J++ 47,4 %, R-lens agrupada 36,1 %, logit lens 28,5 %. La R-lens agrupada es la media no ponderada de los jacobianos experto del mismo ajuste, antes del filtrado J++.

No se han publicado resultados de benchmarks del modelo base Olmo-3-7B-Think en la informacion disponible.

## Requisitos de hardware

- VRAM para la lente: 1,0 GB en fp16 y 2,1 GB en fp32, ademas de la VRAM necesaria para cargar Olmo-3-7B-Think (aproximadamente 14 GB en bf16, 4-5 GB en cuantizacion de 4 bits).
- GPU recomendadas para el ajuste: una NVIDIA B200 fue suficiente (87 minutos el trabajo completo, 73 minutos el shard). Para el ajuste de lentes sobre otros checkpoints, se recomienda B200, H100 o A100 de 80 GB.
- GPU para inferencia de la lente: cualquier GPU consumer con al menos 16 GB (RTX 4090, RTX 4080, RTX 3090) puede cargar el modelo base en cuantizacion de 4 bits y la lente en fp16.
- Cabe en GPU consumer: si, con el modelo base cuantizado (por ejemplo, GGUF Q4_K_M) y la lente en fp16. La lente por si sola ocupa 1 GB.
- Opciones de despliegue: la lente se carga con `torch.load` o con `workspace_lens.utils.load_lens_file`; el modelo base se puede servir con vLLM, llama.cpp, Ollama o TGI para generar las activaciones que se proyectaran.
- Latencia y throughput: no disponibles para la lente. El coste por proyeccion es una multiplicacion matriz-vector de 4096 x 4096 por capa, del orden de decenas de microsegundos en GPU moderna.

## Comparativa con modelos similares

| Artefacto | Modelo base | Capas cubiertas | Formato | Recall@10 macro | Licencia |
|---|---|---|---|---|---|
| J++ lens (esta) | Olmo-3-7B-Think | 31 (0-30) | fp16 y fp32 nativo | 41,6 % | Apache-2.0 |
| J-lens (mhough/olmo3-jacobian-lenses) | Olmo-3-7B-Think | 11 (cada 3 capas) | no disponible | 30,4 % | no disponible |
| J++ lens (danorel/Olmo-3-7B-Instruct-jpp-lens) | Olmo-3-7B-Instruct | no disponible | no disponible | no disponible | no disponible |
| Logit lens (referencia) | Olmo-3-7B-Think | todas | no requiere pesos | 24,7 % | no aplica |

La comparativa se limita a artefactos de interpretabilidad de la misma familia; no se dispone de datos para comparar con lentes de otros modelos (por ejemplo, Llama o Qwen) en la informacion proporcionada.

## Limitaciones y advertencias

- Sin filtro de correccion: la receta conserva solo items que el modelo acierta con un token greedy desde el prompt en texto crudo. Olmo-3-7B-Think lo hizo en 85 de 353 items calificables, por lo que se conservaron todos, tanto para los pesos de experto como para la evaluacion. Algunos items puntuados son hechos que el modelo podria no conocer.
- Un unico ajuste y una unica semilla, sin intervalos de confianza.
- Distribucion de ajuste: los jacobianos se promedian sobre pasajes cortos de WikiText sin plantilla de chat ni bloque think. Las activaciones de conversaciones o transcripciones de razonamiento quedan fuera de esa distribucion.
- Tokens unicos: la lectura solo nombra conceptos con forma superficial de un token.
- No es un modelo generativo: no debe usarse para generar texto ni como sustituto del modelo base.
- Licencia Apache-2.0, compatible con uso comercial, pero el artefacto es de investigacion y no esta validado en produccion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso independiente ni de replicacion por terceros.
- El modelo base Olmo-3-7B-Think puede heredar sesgos y riesgos de alucinacion propios del modelo; la lente no los corrige, solo los hace observables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucrbrtv/Olmo-3-7B-Think-jpp-lens
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Think
- J-lens plana para el mismo checkpoint: https://huggingface.co/mhough/olmo3-jacobian-lenses
- J++ lens para el hermano Instruct: https://huggingface.co/danorel/Olmo-3-7B-Instruct-jpp-lens
- Codigo de ajuste J++: https://github.com/safety-research/jpp_lens
- Referencia bibliografica citada en la model card: Ayonrinde & Lindsey, 2026 (sin enlace disponible)
