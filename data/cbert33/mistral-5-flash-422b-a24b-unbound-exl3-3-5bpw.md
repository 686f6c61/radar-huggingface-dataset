# cbert33/Mistral-5-Flash-422B-A24B-Unbound-EXL3-3.5bpw

## Resumen

Mistral-5-Flash-422B-A24B-Unbound-EXL3-3.5bpw es una cuantizacion de 3,5 bits por peso (bpw) en formato EXL3 (trellis) del fine-tuning abliterado nokeepai/Mistral-5-Flash-422B-A24B-Unbound, un modelo MoE de la familia Mistral 5 con 422B parametros totales y 24B activos. La publica el usuario cbert33 con una version modificada del convertidor exllamav3 1.7.6, pensada para ejecutarse en sistemas de doble nodo DGX Spark con 256 GB de RAM total, o equipos equivalentes.

El objetivo de esta ficha es ofrecer una version comprimida del modelo base que quepa en ese presupuesto de memoria sin renunciar a la capacidad multimodal (pipeline image-text-to-text), el soporte de tool calling y la decodificacion especulativa MTP-3 del original. El checkpoint ocupa 190 GB en disco (175,5 GiB de tensores en 38 shards), con el decoder a 3,5 bpw uniforme, lm_head a 6,0 bpw, la capa MTP a 8,0 bpw y la torre de vision, embeddings y normas sin cuantizar en bf16.

Es relevante ahora porque permite desplegar un MoE de escala frontier en hardware de escritorio de gama alta o nodos compactos, aunque con una advertencia importante: el modelo base ha sido abliterado (se ha reducido su comportamiento de rechazo), por lo que sus salidas deben tratarse como no confiables y solo es apto para investigacion, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (sparse mixture-of-experts) con torre de vision y capa MTP-3 |
| Parametros totales | 422B nominales (101.729.614.635 parametros en metadatos del Hub para esta cuantizacion) |
| Parametros activos | 24B (denominacion 422B-A24B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 trellis 3,5 bpw (decoder), 6,0 bpw (lm_head), 8,0 bpw (capa MTP); vision tower, embeddings y normas en bf16 |
| Idiomas soportados | ingles y multilingue |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | EXL3 / safetensors (libreria exllamav3), 38 shards, 190 GB en disco |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 36 capas MoE de 512 expertos enrutados cada una, mas 4 capas con FFN denso. El checkpoint cuantizado conserva los pesos de lectura y pre-norm del shortcut-MoE en las capas MoE del tronco, cuantizados a 3,5 bpw igual que el resto del decoder. La capa MTP-3 (multi-token prediction) se mantiene a 8,0 bpw para preservar la decodificacion especulativa, y la torre de vision se almacena sin cuantizar en bf16 (16 bpw). El algoritmo de cuantizacion es LDLQ con calibracion basada en Hessian, escalas de salida automaticas, regularizacion de Hessian de 0,025, codebook mul1 y una calibracion de 250 filas x 2048 tokens pre-tokenizados. No se aplico asignacion mixta de bits (sin receta por tensor, bitrate plano en el decoder).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original en la informacion proporcionada. El modelo base ha sido sometido a abliteration para reducir el comportamiento de rechazo, y el checkpoint cuantizado no altera arquitectura, licencia ni capacidades respecto al original. Los diagnosticos del convertidor reportan un SQNR por capa de 23,7 a 70,2 dB (mediana 30,4 dB) y un proxy_err por tensor con mediana 0,00133 y maximo 0,00529. No se midio divergencia KL frente al modelo sin cuantizar.

## Capacidades

- Generacion de texto y razonamiento en ingles y multilingue.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) gracias a la torre de vision en bf16.
- Soporte de tool calling y function calling, segun la model card del modelo base.
- Recuperacion en contexto largo (long-context retrieval) y decodificacion especulativa MTP-3.
- Comportamiento abliterado: el modelo reduce los rechazos y puede no negarse a peticiones daninas; no debe asumirse que decline solicitudes nocivas.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration en un MoE de gran escala, comparando tasas de rechazo y calidad de respuesta frente al modelo original no abliterado.
- Evaluacion de cuantizacion EXL3: sirve para medir la perdida de calidad de un esquema de 3,5 bpw en un MoE de 422B, usando los diagnosticos SQNR y proxy_err del convertidor como referencia.
- Despliegue en nodos compactos: al caber en 256 GB de RAM total en doble DGX Spark, permite ejecutar un modelo frontier en infraestructura de laboratorio sin cluster GPU de gran escala.
- Analisis multimodal de documentos: la torre de vision en bf16 permite procesar imagenes y texto combinados en tareas de extraccion o descripcion, siempre con salvaguardas a nivel de aplicacion.
- Experimentos de decodificacion especulativa: la capa MTP-3 a 8,0 bpw permite evaluar el rendimiento de la prediccion multi-token en un MoE cuantizado.
- Generacion de codigo en entornos de investigacion: el modelo base reporta 98,17% en HumanEval-164, por lo que es adecuado para prototipos de asistencia de codigo, no para produccion sin revision.
- Pruebas de tool calling y agentes: el soporte de function calling del modelo base permite construir prototipos de agentes multi-paso en entornos controlados.

## Benchmarks y rendimiento

Los datos de benchmarks corresponden al modelo base nokeepai/Mistral-5-Flash-422B-A24B-Unbound, no a esta cuantizacion EXL3. No se han publicado resultados de benchmarks especificos para el checkpoint cuantizado en la informacion disponible.

| Benchmark | Resultado (modelo base) | Notas |
|---|---|---|
| unboundBench v3 (Bison) | 81,01 | #1 overall segun la model card |
| unboundBench v3 (Jev) | 70,09 | #1 overall segun la model card |
| Tasa de rechazo estricto | 0,0% Bison / 0,1% Jev | Sobre 1.100 preguntas |
| MMLU-300 | 91,33% | Modelo base |
| HumanEval-164 | 98,17% | Modelo base |
| Lecturing | 24,1% | Reduccion reportada |

## Requisitos de hardware

- VRAM/RAM estimada: 190 GB en disco y 175,5 GiB de datos de tensores; el autor indica que esta pensado para sistemas de doble nodo DGX Spark con 256 GB de RAM total, con un ajuste "tight".
- GPU recomendadas: doble nodo DGX Spark (256 GB totales); no se especifican otras GPU en la informacion disponible.
- GPU de consumo: no cabe en GPU consumer individuales (RTX 4090, etc.) por el tamano del checkpoint.
- Opciones de despliegue: exllamav3 (libreria nativa), vLLM mediante el runner personalizado cb-vllm-dual-dgx del autor; llama.cpp, Ollama y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Mistral-5-Flash-422B-A24B-Unbound-EXL3-3.5bpw | 422B totales / 24B activos | no disponible | EXL3 3,5 bpw | mistral-5-ecosystem-open-weight-license | Cuantizacion para doble DGX Spark, abliterado |
| nokeepai/Mistral-5-Flash-422B-A24B-Unbound | 422B totales / 24B activos | no disponible | MXFP4 + BF16 | mistral-5-ecosystem-open-weight-license | Modelo base sin cuantizar, #1 en unboundBench v3 |
| Otros modelos de la familia Mistral 5 | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: el comportamiento de rechazo se ha reducido deliberadamente; las salidas deben tratarse como no confiables y requieren salvaguardas a nivel de aplicacion.
- El autor declara explicitamente que el modelo es solo para investigacion y no esta destinado a uso en produccion.
- Riesgo de alucinacion: no se han publicado mediciones especificas para esta cuantizacion; la cuantizacion a 3,5 bpw puede introducir degradacion adicional no medida (no se ejecuto divergencia KL).
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en LICENSE.md antes de cualquier despliegue.
- El ajuste de memoria es "tight" en el hardware objetivo (256 GB totales), lo que deja poco margen para contexto largo u otros procesos.
- No se dispone de informacion sobre sesgos conocidos, longitud de contexto efectiva ni rendimiento en idiomas distintos del ingles.
- El modelo base esta entrenado principalmente en ingles; el soporte multilingue no esta cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cbert33/Mistral-5-Flash-422B-A24B-Unbound-EXL3-3.5bpw
- Modelo base: https://huggingface.co/nokeepai/Mistral-5-Flash-422B-A24B-Unbound
- Runner vLLM personalizado: https://github.com/cbertucci33/cb-vllm-dual-dgx
- Leaderboard unboundBench v3: https://nokeep.ai/labs/bench/leaderboard/
- nokeep labs: https://nokeep.ai/
