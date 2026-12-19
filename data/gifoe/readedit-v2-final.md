# gifoe/ReadEdit-v2-Final

## Resumen

ReadEdit v2 (denominado "Arm C" en la documentacion del autor) es un metodo de edicion de conocimiento para modelos de lenguaje grandes, publicado por el usuario gifoe junto con pesos editados y resultados de evaluacion verificados. No es un modelo base entrenado desde cero, sino un conjunto de tecnicas que modifican los pesos de un LLM ya entrenado (concretamente las capas `mlp.down_proj`) para inyectar, corregir o eliminar hechos concretos sin reentrenar el modelo completo. El repositorio incluye el codigo fuente del metodo, los runners de lineas base comparadas (CrispEdit, AlphaEdit+, AlphaEdit, MEMIT, FT-Seq), los resultados JSON de evaluacion en 4 arquitecturas y 8 benchmarks, y checkpoints de pesos editados en 5 capas en formato `bf16` `.safetensors`.

La relevancia del proyecto radica en que propone un metodo unificado sin ajustes especificos por arquitectura ("zero per-architecture overrides"), validado en Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3, Gemma-2-9B-it y Qwen3-8B. La innovacion tecnica principal es el precondicionamiento de raiz cuadrada exacto libre de matrices ("Matrix-Free Exact Precision Square-Root Preconditioning"), que combina preservacion publica de Kronecker (`PublicRoot`) con un historial en linea de margenes de logit emparejados (`RootHistory`), junto con Adam en coordenadas blanqueadas, una region de confianza constante y repeticion de cobertura (`R8-Cov`) sobre 5 capas distribuidas.

El tamano del repositorio es de aproximadamente 0,1 GB, lo que corresponde a los pesos editados de 5 capas (cada checkpoint ocupa entre 0,47 y 0,55 GiB en `bf16`). La licencia es MIT. No se dispone de informacion sobre el pipeline, los idiomas soportados ni el numero de descargas (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Metodo de edicion de conocimiento sobre LLM transformer (no es un modelo base propio) |
| Parametros totales | No disponible (depende del modelo base: 7B-9B en las evaluaciones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos editados en `bf16`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`bf16`), checkpoints de 5 capas `mlp.down_proj.weight` |

## Arquitectura y entrenamiento

ReadEdit v2 no entrena un modelo desde cero, sino que aplica una actualizacion de pesos especifica a 5 capas `mlp.down_proj` por arquitectura sobre modelos base congelados (`W0`). El metodo combina tres componentes: (1) un precondicionador de raiz cuadrada de precision exacta libre de matrices, definido como $FF^\top = (\mathbf{T}^{-1} + \kappa \mathbf{J}^\top \mathbf{J})^{-1}$, que integra preservacion publica de Kronecker (`PublicRoot`, con $p(\lambda)=1/(1+\lambda)$ de rango 1024 y $q(\mu)=0.25+0.75/(1+0.25\mu)$ de rango 256, normalizado por traza) y un historial en linea de margenes de logit emparejados (`RootHistory`, capacidad 128 = 64 FIFO + 64 reservoir, $\kappa=9.0$, factor de raiz cuadrada exacto de Woodbury); (2) Adam en coordenadas blanqueadas con region de confianza constante (`const56`, $\rho_0=0.0056$); y (3) repeticion de cobertura (`R8-Cov`).

El repositorio documenta evaluaciones verificadas en 4 arquitecturas (Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3, Gemma-2-9B-it, Qwen3-8B) y 8 benchmarks de edicion de conocimiento, con resultados organizados en "waves" (83A a 86). Se incluyen ablaciones de mecanismo `A1-A7`, 3 ordenes de edicion aleatorios (17/43/97) y diagnosticos de 4 vistas. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO, ya que el modelo base no se entrena aqui.

## Capacidades

- Edicion de conocimiento en LLM: inyeccion, correccion y eliminacion de hechos concretos modificando pesos de 5 capas `mlp.down_proj`.
- Evaluacion en 8 benchmarks de edicion de conocimiento: `WikiBigEdit-Seq-2000`, `AlphaSet (K0/KI/KP)`, `MQuAKE`, `Wiki-5000 (+5 capabilities)`, `MQuAKE-CF-3K`, `UnFine-UnKE`, `ConceptEdit`, `HalluEditBench`, `DUnE`, `MLaKE`.
- Hot-swapping de pesos editados: carga de `edited_5layers.safetensors` sobre modelos base congelados mediante `safetensors.torch.load_file`.
- Comparacion con lineas base: CrispEdit, AlphaEdit+, AlphaEdit, MEMIT y FT-Seq.
- Soporte multi-arquitectura: Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3, Gemma-2-9B-it y Qwen3-8B.
- No se dispone de informacion sobre tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Correccion de hechos obsoletos en produccion: actualizar el conocimiento de un LLM desplegado (por ejemplo, un cambio de politica o una cifra actualizada) sin reentrenar el modelo completo, aplicando el checkpoint editado de 5 capas sobre el modelo base congelado.
- Eliminacion de informacion sensible o incorrecta: usar el metodo para editar hechos especificos que el modelo memorizo y que no deberian recuperarse, con evaluacion en `HalluEditBench` y `UnFine-UnKE`.
- Investigacion en edicion de conocimiento: reproducir los resultados de las waves 83A-86 con los JSON y predicciones incluidos, y comparar contra CrispEdit, AlphaEdit+, AlphaEdit, MEMIT y FT-Seq usando los runners incluidos.
- Evaluacion de robustez de ediciones: aplicar las ablaciones `A1-A7` y los 3 ordenes de edicion aleatorios (17/43/97) para medir la estabilidad del metodo ante secuencias de edicion distintas.
- Despliegue de modelos especializados por dominio: generar checkpoints editados para un dominio concreto (por ejemplo, `Wiki-5000` o `ConceptEdit`) y servirlos como variante del modelo base sin duplicar el peso completo.
- Auditoria de metodos de edicion: usar los diagnosticos de 4 vistas (`Llama UnFine`) y las metricas verificadas para comparar la fidelidad y la generalizacion de ediciones entre arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. El repositorio referencia resultados JSON verificados en `results/` para 8 benchmarks y 4 arquitecturas, pero los valores concretos no aparecen en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; depende del modelo base (7B-9B en las evaluaciones) y de la cuantizacion elegida.
- Pesos editados: cada checkpoint de 5 capas ocupa entre 0,47 y 0,55 GiB en `bf16`, por lo que el coste adicional sobre el modelo base es minimo.
- GPU recomendadas: no disponible. Para los modelos base de 7B-9B en `bf16` se requiere aproximadamente 14-18 GB de VRAM, lo que permite ejecucion en RTX 4090 (24 GB) y GPUs de datacenter (A100, H100).
- Cabe en consumer GPU: si, para los modelos base de 7B-9B en `bf16` en GPUs de 24 GB como la RTX 4090; en cuantizaciones menores de 8 bits cabria en GPUs de 12-16 GB.
- Opciones de despliegue: no se documentan en la informacion disponible; el flujo de hot-swapping usa `safetensors` y PyTorch directamente sobre el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Metodo | Tipo | Arquitecturas evaluadas | Licencia | Disponibilidad |
|---|---|---|---|---|
| ReadEdit v2 (Arm C) | Edicion de conocimiento (5 capas `mlp.down_proj`) | Llama-3.1-8B, Mistral-7B-v0.3, Gemma-2-9B, Qwen3-8B | MIT | Repo publico con codigo, resultados y pesos |
| CrispEdit | Linea base de edicion | Incluida en los runners del repo | No disponible | Runner incluido en el repo |
| AlphaEdit / AlphaEdit+ | Linea base de edicion | Incluida en los runners del repo | No disponible | Runner incluido en el repo |
| MEMIT | Linea base de edicion | Incluida en los runners del repo | No disponible | Runner incluido en el repo |
| FT-Seq | Linea base de ajuste secuencial | Incluida en los runners del repo | No disponible | Runner incluido en el repo |

No se dispone de datos numericos comparativos en la informacion proporcionada; la comparativa se limita a la disponibilidad de los metodos y las arquitecturas evaluadas.

## Limitaciones y advertencias

- No es un modelo base: requiere un LLM subyacente (Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3, Gemma-2-9B-it o Qwen3-8B) para funcionar; los pesos del repo solo cubren 5 capas `mlp.down_proj`.
- Los resultados de benchmarks estan referenciados pero no incluidos en la model card; es necesario consultar los JSON en `results/` para verificar cifras.
- La edicion de conocimiento puede degradar capacidades no editadas; el repo incluye evaluaciones de "5 capabilities" y `UnFine-UnKE` para medir este efecto, pero no se aportan cifras en la informacion disponible.
- Riesgo de alucinacion: no evaluado de forma explicita en la informacion disponible; `HalluEditBench` aparece como benchmark, pero sin resultados publicados aqui.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveat de produccion: el metodo modifica pesos de forma permanente sobre el modelo base; es necesario versionar los checkpoints editados y validar que las ediciones no interfieran con otras capacidades antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gifoe/ReadEdit-v2-Final
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
