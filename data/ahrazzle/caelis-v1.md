# ahrazzle/caelis-v1

## Resumen

Caelis v1 (`ahrazzle/caelis-v1`) es un modelo de extraccion de caracteristicas de 174.999 parametros desarrollado por Moissanite Labs / Foundation-0, disenado especificamente para razonamiento relacional y emparejamiento de estructuras sobre vectores, grafos y operadores. No es un modelo de generacion de texto: su proposito es comparar relaciones ternarias de forma invariante a rotaciones, reescalados y renombrado de coordenadas, un problema donde los transformers estandar fallan al memorizar la notacion superficial en lugar de la estructura subyacente.

La arquitectura, construida desde cero, opera nativamente sobre la esfera unidad y combina elevaciones triangulares de Cayley-Menger (3-body) con transporte ortogonal Woodbury-Cayley y mezcla isotropica Walsh-Hadamard. El modelo carece de embeddings posicionales y esta respaldado por 177 teoremas verificados en Lean 4.36.0 con conjuntos de axiomas vacios.

Su relevancia actual radica en que demuestra que una arquitectura de menos de 200.000 parametros puede superar a un LLM de 2B en tareas de asociatividad algebraica fuera de distribucion (0,9861 frente a 0,2656 de accuracy OOD) con un consumo energetico 1.082,9 veces menor por consulta. Es una prueba de concepto de arquitectura frontier, no un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red relacional hiperesferica con elevaciones triangulares Cayley-Menger (3-body), transporte ortogonal Woodbury-Cayley y mezcla Walsh-Hadamard; sin embeddings posicionales |
| Parametros totales | 174.999 (771.604 bytes en `model.safetensors`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de feature-extraction sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor reporta evaluacion en FP32 y BF16) |
| Idiomas soportados | Ingles (etiqueta `en`); el modelo opera sobre representaciones vectoriales, no sobre texto libre |
| Licencia | Apache 2.0 (arquitectura original from-scratch) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Caelis v1 se compone de tres etapas relacionales: una etapa Layer-0 de elevacion triangular bilineal existencial de 2 saltos, agnostica a la tarea y equivariante bajo permutaciones, que combina contracciones de salida, fuente compartida y destino compartido mediante un tallo de conjuncion SwiGLU; seguida de dos bloques esfericos Cayley-Menger de 3 cuerpos que calculan el determinante factorizado de la matriz de Gram y el producto triple ciclico sin materializar tensores 5D. La motivacion es superar el muro de expresividad de la atencion relacional por pares (1-WL message passing), incapaz de conjugar dos caminos de 2 saltos a traves de un testigo intermedio compartido, lo que impide aprender leyes como la asociatividad algebraica.

El modelo no emplea embeddings posicionales ni representaciones de coordenadas o radices discretas, ya que estas se tratan como artefactos de notacion. La invarianza de gauge bajo $SO(d)$ y reescalados positivos se respalda con 177 teoremas en Lean 4.36.0 con axiomas vacios y cero dependencias externas. La deriva empirica maxima de logits en FP32 es de 1,07e-6 bajo 32 rotaciones de Haar en $SO(8)$, con una deriva media de orbita en held-out de 9,15e-9 y tasa de cambio de prediccion de 0,0000. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si se empleo RLHF o DPO.

## Capacidades

- Emparejamiento de estructuras y razonamiento relacional sobre vectores, grafos y operadores.
- Deteccion de leyes algebraicas de 3 cuerpos, como la asociatividad $(a * b) * c = a * (b * c)$.
- Invarianza exacta a rotaciones $SO(d)$, reescalados positivos y renombrado de coordenadas.
- Extraccion de caracteristicas compatible con `transformers` (`AutoModel`, pipeline `feature-extraction`).
- Evaluacion de si un sistema ha aprendido un patron o solo ha memorizado su notacion.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Verificacion de aprendizaje estructural en investigacion: usar Caelis como sonda para distinguir si un modelo o sistema ha aprendido una regla algebraica real o su forma superficial, comparando su accuracy OOD con la de arquitecturas candidatas bajo rotaciones y reescalados controlados.
- Pruebas de robustez de gauge en pipelines de representacion: integrar Caelis como extractor de caracteristicas invariantes para comprobar si las representaciones de un sistema aguas arriba permanecen estables ante transformaciones ortogonales y cambios de base.
- Emparejamiento de grafos y estructuras moleculares: aplicar las elevaciones triangulares de 3 cuerpos para comparar subestructuras de grafos donde la notacion (etiquetas, orden de nodos) es arbitraria pero la topologia relacional es la propiedad relevante.
- Validacion formal de algebra en pipelines de demostracion: aprovechar los 177 teoremas Lean 4 que respaldan las garantias de invarianza y determinante como componente verificado en flujos de razonamiento simbolico asistido.
- Investigacion en eficiencia energetica de inferencia: emplear el modelo como referencia de bajo consumo (0,008093 J por consulta en NVIDIA A10) para comparar el coste energetico de arquitecturas relacionales frente a LLM de gran escala en tareas acotadas.
- Prototipado de arquitecturas frontier: usar el checkpoint como base de experimentacion para nuevas variantes de atencion relacional, dado su tamano reducido (174.999 parametros) y su licencia Apache 2.0 permisiva.

## Benchmarks y rendimiento

Resultados reportados por el autor, medidos en NVIDIA A10:

| Tarea / metrica | Caelis v1 | Mejor baseline |
|---|---|---|
| Accuracy OOD media (held-out) | 0,9861 | 0,3184 (transformer de tokens discretos) |
| Accuracy OOD media (checkpoint unificado) | 0,9906 | No disponible |
| E1 (asociatividad algebraica, OOD) | 0,9583 (3 semillas) / 0,9750 (unificado) | 0,6104 (baseline Stage-1 por pares) |
| E2 (OOD) | 1,0000 | No disponible |
| E3 (OOD) | 1,0000 / 0,9969 (unificado) | No disponible |
| Baseline discreto B0 | — | 0,3184 |
| Baseline euclideo B1 | — | 0,2549 |
| Baseline `google/gemma-4-E2B-it` BF16 zero-shot (B2) | — | 0,2656 |
| Energia por consulta | 0,008093 J | 8,763784 J (LLM de 2B) |

La ventaja reportada frente al mejor baseline es de +72,05 puntos porcentuales en accuracy OOD, con un consumo energetico 1.082,9 veces menor, medido mediante polling NVML a ~49 Hz. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en FP32 (771.604 bytes en safetensors), por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: el autor evaluo en NVIDIA A10; cualquier GPU moderna (RTX 4090, A100, H100) es sobradamente suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: `transformers` con `custom_code` (requiere `trust_remote_code=True`); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de generacion de texto.
- Latencia y throughput: no disponibles; el dato de energia por consulta (0,008093 J) sugiere latencias muy bajas, pero no se reportan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OOD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caelis v1 | 174.999 | No disponible | 0,9861 (media OOD) | Apache 2.0 | Hugging Face |
| `google/gemma-4-E2B-it` (BF16 zero-shot) | ~2B | No disponible | 0,2656 (baseline B2) | No disponible | Hugging Face |
| Baseline discreto B0 (transformer de tokens) | No disponible | No disponible | 0,3184 | No disponible | No disponible |
| Baseline euclideo B1 | No disponible | No disponible | 0,2549 | No disponible | No disponible |

La comparativa se limita a los baselines reportados por el autor en la misma evaluacion; no se dispone de modelos directamente equivalentes de la misma categoria (arquitecturas relacionales hiperesfericas de 3 cuerpos) para una comparacion externa.

## Limitaciones y advertencias

- No es un modelo de generacion de texto: no debe emplearse para conversacion, codigo, matematicas generales ni tareas linguisticas.
- Solo soporta ingles como idioma etiquetado y opera sobre representaciones vectoriales, no sobre texto libre.
- El rendimiento reportado (0,9861 OOD) procede de evaluaciones internas del autor en tareas E1/E2/E3 especificas; no hay validacion independiente ni benchmarks estandar.
- Requiere `custom_code` y `trust_remote_code=True` en `transformers`, lo que implica ejecutar codigo del autor.
- El modelo tiene 111 descargas y 1 like: es un checkpoint de investigacion con adopcion minima y sin soporte comunitario documentado.
- Las garantias de invarianza dependen de los 177 teoremas Lean 4 y de la implementacion FP32; el comportamiento en cuantizaciones no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion externa y de documentacion de entrenamiento desaconseja su uso en produccion sin evaluacion propia.
- Riesgo de alucinacion no aplica en el sentido habitual (no genera texto), pero si existe riesgo de que el modelo produzca extracciones erroneas fuera de su dominio de entrenamiento, no documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/caelis-v1
- Coleccion Frontier Architecture POCs: https://huggingface.co/collections/ahrazzle/frontier-architecture-pocs
- GitHub (Foundation-0/continuum): https://github.com/Foundation-0/continuum
- Licencia: https://huggingface.co/ahrazzle/caelis-v1/blob/main/LICENSE
