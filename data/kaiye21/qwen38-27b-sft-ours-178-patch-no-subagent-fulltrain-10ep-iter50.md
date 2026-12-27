# kaiye21/qwen38-27b-sft-ours-178-patch-no-subagent-fulltrain-10ep-iter50

## Resumen

`kaiye21/qwen38-27b-sft-ours-178-patch-no-subagent-fulltrain-10ep-iter50` es un checkpoint intermedio de afinado supervisado (SFT) de parametros completos sobre un backbone de texto denominado Qwen3.8-27B, publicado por el usuario kaiye21 en Hugging Face bajo licencia Apache 2.0. No es un modelo base nuevo, sino un experimento de investigacion: el paso 50 de 110 pasos de optimizador de un entrenamiento de 10 epocas sobre 178 trayectorias seleccionadas, correspondiente a la epoca 5.

El proposito del experimento es un estudio de ablacion sobre trayectorias de agente sin subagentes. El autor selecciono 178 trayectorias de un conjunto compartido de 500, manteniendo las cuotas de peticiones del control aleatorio y priorizando clusters distintos de ediciones y hunks de diff observados (agrupamiento de cambios de codigo). El entrenamiento uso empaquetado offline con contexto de 262.144 tokens, precision BF16 y paralelismo en 8 GPU (TP 2, CP 4).

Su relevancia es acotada: se trata de un artefacto reproducible para estudiar el efecto de la seleccion de datos en SFT con contexto muy largo, no de un modelo listo para produccion. La validacion estuvo desactivada durante el entrenamiento y la perdida registrada en el paso 50 fue 0,626983.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen (tag `qwen3_5_text`); incluye 15 tensores MTP sin cambios heredados del modelo base |
| Parametros totales | No disponible (el autor no verifica el recuento de parametros) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (empaquetado offline durante el entrenamiento) |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors en BF16; no se publican versiones cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

Datos adicionales del entrenamiento: precision BF16; batch global 4 con micro-batch 1; AdamW con weight decay 0,01 y gradiente recortado a 3,0; learning rate pico 5e-6, minimo 5e-7, decaimiento coseno con 15 pasos de calentamiento; learning rate en el paso 50 de 3,65381e-06; 41 paquetes por epoca; 11 pasos de optimizador planificados por epoca.

## Arquitectura y entrenamiento

El modelo parte de un backbone de texto Qwen3.8-27B y se somete a SFT de parametros completos, sin adaptadores de bajo rango. El export conserva los 15 tensores MTP del modelo base sin modificar, lo que apunta a un uso del modulo de prediccion multi-token para decodificacion especulativa; el autor no documenta cambios en ese modulo. El pipeline de entrenamiento usa paralelismo tensorial (TP 2) y de contexto (CP 4) en 8 GPU, con empaquetado offline hasta 262.144 tokens por secuencia.

Los datos provienen de un subconjunto de 178 trayectorias etiquetadas como "no subagente" dentro de un pool compartido de 500 trayectorias, que cubren 61 textos de peticion de usuario distintos. La seleccion reutiliza las cuotas de peticion del control aleatorio y prioriza clusters distintos de ediciones observadas y de hunks de diff. El autor remite a un informe de ablacion de rollouts (`rollout-ablation.md`) para describir la recogida de datos, los metodos de seleccion, los presupuestos de entrenamiento emparejados y las limitaciones del estudio. No se documenta el uso de RLHF, DPO u otras fases de alineamiento por preferencias, ni el numero de tokens totales vistos en el entrenamiento.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Copia y edicion de codigo por diffs, dado que el diseno del experimento agrupa explicitamente ediciones y hunks de diff observados en las trayectorias.
- Seguimiento de instrucciones de usuario en tareas de edicion de codigo, en el alcance limitado de las 61 peticiones cubiertas por el conjunto de SFT.
- Contexto largo: el entrenamiento asume secuencias de hasta 262.144 tokens, lo que habilita tareas con repositorios extensos o historiales conversacionales largos.
- Compatible con endpoints gestionados (etiqueta `endpoints_compatible`).
- Decodificacion multi-token: el export conserva los tensores MTP del modelo base.
- No se documenta soporte de tool calling, razonamiento multi-paso tipo agente con subagentes (la seleccion excluye explicitamente las trayectorias con subagentes), vision, audio ni capacidades multilingues verificadas.

## Casos de uso

- Estudio de ablacion de seleccion de datos: usar este checkpoint junto al control aleatorio de presupuesto emparejado para cuantificar el efecto de la seleccion por clustering de diffs sobre la calidad del ajuste.
- Evaluacion de checkpoints intermedios de SFT: el paso 50 de 110 permite analizar la dinamica de la perdida (0,626983) frente a checkpoints posteriores sin reentrenar.
- Edicion de codigo con diffs en repositorios grandes: el entrenamiento con 262.144 tokens de contexto encaja con tareas que requieren cargar un arbol de ficheros amplio y emitir parches, dado que las trayectorias se agruparon por hunks de diff.
- Base para experimentos de decodificacion especulativa: los 15 tensores MTP sin cambiar permiten probar cabezas multi-token sobre el checkpoint afinado.
- Reproduccion de pipelines de SFT con paralelismo combinado TP/CP: la configuracion documentada (TP 2, CP 4, batch global 4, AdamW con coseno) sirve como plantilla de validacion.
- Pruebas de regresion sobre el backbone Qwen3.8-27B: medir deriva y olvido catastrófico tras 50 pasos de SFT a baja tasa de aprendizaje (pico 5e-6).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El autor no documenta parametros verificados y el recuento del repositorio (54,7 GB) incluye el checkpoint en BF16 y el modelo base, por lo que no permite inferir requisitos de forma fiable.
- GPU empleadas en entrenamiento: 8 GPU con TP 2, CP 4, PP 1 y DP 1 en BF16. El modelo o los modelos concretos no se especifican.
- Cabe en GPU de consumo: no determinado en la informacion proporcionada; en BF16 el peso del repositorio (54,7 GB) excede la VRAM de las GPU de consumo tipicas, pero no se aportan mediciones de VRAM.
- Opciones de despliegue: compatible con la libreria transformers y con endpoints gestionados (tags `transformers`, `endpoints_compatible`). No se documentan soportes de vLLM, llama.cpp, Ollama o TGI, ni hay pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se han proporcionado datos de modelos comparables ni resultados de benchmarks que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 50 de 110, epoca 5 de 10), no un modelo final; su calidad puede degradarse o cambiar en pasos posteriores.
- La validacion se desactivo durante el entrenamiento, de modo que no hay evidencia de evaluacion independiente del checkpoint.
- Conjunto de entrenamiento muy pequeno y estrecho: 178 trayectorias y 61 peticiones de usuario distintas, con presupuesto de 11 pasos de optimizador por epoca y batch global 4. Riesgo alto de sobreajuste y de degradacion fuera de la distribucion cubierta.
- Las trayectorias con subagentes se excluyeron explicitamente: el modelo no esta entrenado para ese patron de uso.
- El nombre del repositorio y la model card no verifican el recuento de parametros ni los idiomas soportados; no debe asumirse cobertura multilingue.
- Riesgo de alucinacion no evaluado: no hay benchmarks ni mediciones de factualidad.
- Licencia Apache 2.0 heredada del modelo base documentado; conviene verificar la licencia efectiva del backbone Qwen3.8-27B antes de uso comercial.
- El modelo hereda cualquier sesgo presente en el backbone y en las trayectorias de origen, que no se describen en detalle.
- Tamano de repositorio de 54,7 GB: la infraestructura de descarga y almacenamiento debe dimensionarse en consecuencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaiye21/qwen38-27b-sft-ours-178-patch-no-subagent-fulltrain-10ep-iter50
- Informe de ablacion de rollouts (referenciado en la model card): `rollout-ablation.md` en el repositorio del modelo.
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a este checkpoint.
