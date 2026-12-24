# dimitarpg13/semsimula-fock-parflm-depthcond-vtheta

## Resumen

`semsimula-fock-parflm-depthcond-vtheta` es un modelo de lenguaje experimental de escala TinyStories desarrollado por el usuario dimitarpg13 dentro del marco Semantic Simulation. No es un transformer: se trata de un "conservative language model" basado en mecánica lagrangiana, con un potencial escalar acotado `V_theta` implementado como suma de pozos gaussianos por contexto, más un módulo de registros virtuales de Fock con disciplina LIFO y enrutamiento disperso. El objetivo declarado es estudiar si una forma de potencial estructurada y acotada puede competir con alternativas sin restricciones (MLP o mezclas log-sum-exp) en la misma escala.

La relevancia del checkpoint no es el rendimiento bruto, sino la ablación que documenta: con d=256, L=8 y 16 000 pasos sobre TinyStories, el potencial gaussiano acotado obtiene 16,33 de perplejidad de validación frente a 10,90 (SQ3) y 9,70 (MLP) de sus hermanos. La model card lo presenta explícitamente como un estudio de diseño de la familia de potenciales `V_theta`, no como un modelo recomendado para producción. La misma familia, a mayor escala (d=384, L=16) y con más canales de contexto (`n_ctx=5`), alcanza 27,23 PPL sobre OpenWebText.

El modelo se entrenó desde el paso 0 con `prefix_causal_registers=True`, por lo que, según el autor, no requirió reentrenamiento correctivo por fuga causal, a diferencia de sus dos hermanos. Los pesos se distribuyen en un repositorio de 0,2 GB, con 69 descargas y sin likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM v2.1 no transformer, sin bloques de atencion: integracion lagrangiana de 8 pasos con potencial escalar `V_theta` (mezcla de gaussianas acotada y condicionada por profundidad), enrutamiento disperso `V_phi` via MLP y Gumbel-softmax (top-k=8), y pool de 16 registros virtuales de Fock (LIFO con decaimiento de saliencia) |
| Parametros totales | No disponible (la model card solo indica d=256 y L=8 para este checkpoint; el hermano OpenWebText declara 53,4M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos en PyTorch/safetensors; no se documenta GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`library_name: pytorch`), repositorio de 0,2 GB |

Dimensiones parciales conocidas: `d=256`, `L=8`, `n_ctx=4` canales xi, 8 pozos gaussianos por canal (32 centros atractores en total), `M=16` registros virtuales, `k=8` vecinos en el enrutamiento disperso, potencial acotado en `[-4, 0]`.

## Arquitectura y entrenamiento

La arquitectura sustituye la atencion por una integracion de pasos discretsos. En cada paso `g` de 0 a 7 se calculan cuatro canales xi mediante EMA causal (`xi^(m)_t = causal_ema(h, alpha_m)`). Sobre cada canal se construye un potencial condicionado por profundidad: se suma un código de profundidad aprendido `e_g^(m)` y se evalúa `V_m = -sum_k w_k^m exp(-0.5 a_k^m (h - mu_k^m)^2)` con 8 pozos por canal. La fuerza `f_theta` es el gradiente analítico de `V_theta`, de forma cerrada y magnitud acotada por construcción. En paralelo, un potencial de pares `V_phi` (MLP estructural competitivo) puntúa todos los pares `s <= t`, selecciona `k=8` vecinos con Gumbel-softmax y calcula su gradiente mediante autograd. El estado se mantiene además en un pool de 16 registros virtuales con puertas de creación Q/K/V, disciplina LIFO y decaimiento de saliencia. El autor etiqueta el diseño como geometría riemanniana y geodésicas riemannianas.

El entrenamiento se hizo sobre el dataset `roneneldan/TinyStories` durante aproximadamente 16 000 pasos. La model card destaca que el checkpoint se entrenó desde el primer paso con `prefix_causal_registers=True`, y que las sondas de perturbación futura bit-exactas y las comprobaciones de PPL honesta frente a estándar pasaron limpiamente durante todo el entrenamiento. No se documentan en la información disponible detalles sobre volumen de tokens procesados, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion condicional de texto en ingles sobre textos de estilo TinyStories (vocabulario y estructura simples, narrativa infantil).
- Modelado autoregresivo con estado explicito en registros virtuales de Fock, no mediante atencion.
- Potencial interpretable: 32 centros atractores explicitos, uno por banco y horizonte temporal, con codigo de profundidad por capa.
- Enrutamiento disperso de contexto por pares (top-k=8), que limita el coste frente a atencion densa.
- Acotacion garantizada del potencial (`V_theta` en `[-4, 0]`) y de la magnitud de fuerza, util para estudiar estabilidad de la dinamica.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Estudio academico de modelos no transformer: sirve como referencia reproducible para comparar dinamicas lagrangianas con potenciales acotados frente a MLP y mezclas sin restriccion en una misma escala y dataset.
- Ablacion controlada de acotacion: permite medir el coste en perplejidad de imponer un potencial en `[-4, 0]` frente a alternativas sin limite (6,63 PPL respecto al baseline MLP en TinyStories).
- Experimentos de interpretabilidad mecanistica: los 32 centros atractores por banco y el codigo de profundidad por capa facilitan rastrear que atractor domina una generacion concreta.
- Verificacion de mecanismos anti-fuga causal: el checkpoint se entrenó sin fuga por diseno, por lo que resulta util como punto de partida limpio para sondas de perturbacion futura.
- Prototipado de generacion de historias cortas en ingles con modelos de muy bajo peso (repo de 0,2 GB), para validar pipelines de evaluacion antes de pasar a checkpoints mayores.
- Investigacion sobre registros virtuales con disciplina tipo pila: el pool LIFO con decaimiento de saliencia permite experimentar con memoria de trabajo acotada en tareas narrativas de corto alcance.
- Base para arquitecturas fisico-informadas: investigacion en modelos con conservatividad controlada aplicada a generacion de texto, ya que el modulo `V_phi` y el pool de registros son reutilizables en variantes mayores.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false`), tarea text-generation, split validation de TinyStories:

| Metrica | Valor |
|---|---|
| Perplejidad de validacion (depth-conditioned multi-context Gaussian) | 16,33 |

Comparativa en la misma escala (d=256, L=8, ~16k pasos) segun la model card del autor:

| Modelo | Perplejidad | Acotacion del potencial | Historia de fuga causal |
|---|---|---|---|
| semsimula-fock-parflm-depthcond-vtheta (este) | 16,33 | Acotado, `V_theta` en `[-4, 0]` | Entrenado sin fuga desde el inicio |
| semsimula-fock-parflm-structured-vtheta | 10,90 | Sin acotar (mezcla log-sum-exp) | Reentrenado con correccion (+0,54 PPL) |
| semsimula-fock-parflm (MLP) | 9,70 | Sin acotar | Reentrenado con correccion (+0,40 PPL) |
| semsimula-fock-parflm-depthcond-vtheta-openwebtext (escala mayor, d=384, L=16, 53,4M params) | 27,23 | Acotado | No disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita. El repositorio ocupa 0,2 GB, lo que sugiere pesos en precision completa o media del orden de cientos de megabytes y una huella de inferencia muy pequena; el numero exacto de parametros no esta declarado.
- GPU recomendadas: no disponible. Por el tamano de artefacto cabe con holgura en cualquier GPU consumer, incluida una RTX 3060 de 12 GB o incluso integradas, aunque la model card no publica guia de despliegue.
- Cabezas de ensayo en consumer GPU: si, previsiblemente, dado el tamano del repositorio, aunque sin datos oficiales de consumo.
- Opciones de despliegue: solo se documenta PyTorch (`library_name: pytorch`). No se han publicado configuraciones para vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no transformer sin bloques de atencion, la compatibilidad con servidores estandar no esta garantizada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-fock-parflm-depthcond-vtheta (este) | No disponible (d=256, L=8) | No disponible | 16,33 | CC-BY-4.0 | HF, PyTorch |
| semsimula-fock-parflm (MLP) | No disponible (misma escala) | No disponible | 9,70 | No disponible en la informacion | HF, PyTorch |
| semsimula-fock-parflm-structured-vtheta (SQ3) | No disponible (misma escala) | No disponible | 10,90 | No disponible en la informacion | HF, PyTorch |
| semsimula-fock-parflm-depthcond-vtheta-openwebtext | 53,4M | No disponible | 27,23 (OpenWebText) | No disponible en la informacion | HF, PyTorch |

No se dispone de datos en la informacion proporcionada para comparar con modelos transformer de escala TinyStories ni con alternativas fuera de la familia SPLM.

## Limitaciones y advertencias

- Rendimiento suboptimo intencionado: el autor indica que este checkpoint no debe elegirse por su PPL, sino por estudiar un potencial acotado y condicionado por horizonte. Queda 6,63 puntos por detras del baseline MLP en el mismo regimen.
- Escala de juguete: entrenado sobre TinyStories (~16k pasos, d=256, L=8), con vocabulario y sintaxis muy restringidos; no es adecuado para generacion abierta en dominios generales.
- Solo ingles: la model card declara unicamente `en`.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en un modelo de este tamano y dataset, la generacion coherente fuera de la distribucion TinyStories debe darse por poco fiable.
- Sesgos: no se documentan evaluaciones de sesgo; TinyStories es un corpus sintetico de narrativa infantil con sesgos propios del generador.
- Licencia: CC-BY-4.0 permite uso comercial con atribucion, pero el marco Semantic Simulation se asocia a DOI propio que conviene citar. No hay restricciones adicionales documentadas.
- Compatibilidad de despliegue: al ser un modelo no transformer sin bloques de atencion y solo publicado en PyTorch, no se ha verificado su integracion en servidores de inferencia estandar; debe revisarse el codigo de definicion antes de llevarlo a produccion.
- Datos de evaluacion marcados como `verified: false`: la perplejidad de 16,33 es una declaracion del autor sin verificacion independiente.
- No se documenta longitud de contexto, numero de parametros ni consumo de memoria; cualquier planificacion de despliegue debe partir de la inspeccion directa del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-depthcond-vtheta
- Hermano OpenWebText: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-depthcond-vtheta-openwebtext
- Baseline MLP: https://huggingface.co/dimitarpg13/semsimula-fock-parflm
- Hermano SQ3 structured: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-structured-vtheta
- Framework Semantic Simulation (DOI): https://doi.org/10.5281/zenodo.19712427
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
