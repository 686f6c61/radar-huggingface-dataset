# mradermacher/helmsman-4b-GGUF

## Resumen

Helmsman-4b es un modelo de lenguaje de 4.022 millones de parametros (aproximadamente 4B) desarrollado originalmente por sinhaankur y distribuido en formato GGUF por mradermacher. Se trata de un modelo derivado de la familia Qwen3, segun indica la etiqueta `qwen3` de la model card, y obtenido mediante un proceso de destilacion con QLoRA y posterior fusion (merged) de pesos. Esta orientado a inferencia local y en dispositivo (on-device), con un enfoque personal y experimental.

El modelo se publica bajo licencia AGPL-3.0, una licencia copyleft fuerte que condiciona de forma importante su uso comercial. Su unico idioma declarado es el ingles. La model card original no proporciona detalles sobre la longitud de contexto, la composicion del dataset de entrenamiento ni el proceso de alineacion, por lo que buena parte de las especificaciones tecnicas quedan como no disponibles.

La relevancia de esta ficha radica en que el repositorio de mradermacher ofrece una bateria completa de cuantizaciones GGUF estaticas (desde Q2_K hasta f16), lo que facilita su despliegue en hardware de consumo mediante llama.cpp u Ollama. No obstante, la ausencia de benchmarks publicados y de documentacion tecnica detallada obliga a tratar el modelo con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3, segun etiquetas) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | en (ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base `sinhaankur/helmsman-4b` se construyo mediante destilacion con QLoRA y fusion de pesos (merged), partiendo de la arquitectura Qwen3. Las etiquetas del repositorio (`qwen3`, `distillation`, `qlora`, `merged`) confirman este linaje, pero la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

El repositorio de mradermacher corresponde a cuantizaciones estaticas del modelo base, generadas con la version 2 del proceso de cuantizacion y con cuantizacion de tensores de salida activada. No se han publicado cuantizaciones ponderadas ni con imatrix en el momento de la ultima actualizacion. El tamano total del repositorio es de 36,4 GB, repartido entre las distintas variantes GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational`.
- Razonamiento basico y respuesta a instrucciones derivado de su base Qwen3, aunque no hay documentacion que lo confirme explicitamente.
- Inferencia local y en dispositivo (`on-device`, `local-llm`), optimizada para ejecucion con llama.cpp y compatible con endpoints.
- Compatibilidad con la libreria transformers para el modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: al tratarse de un modelo de 4B con cuantizaciones desde 1,8 GB, permite levantar un chatbot en ingles en un portatil sin GPU dedicada usando Ollama o llama.cpp, ideal para pruebas de concepto rapidas.
- Experimentacion con destilacion y QLoRA: investigadores que quieran reproducir o estudiar el pipeline de destilacion y fusion de pesos pueden usar este modelo como referencia, dado su linaje documentado en las etiquetas.
- Inferencia en dispositivos con recursos limitados: la variante Q4_K_S (2,5 GB) o Q2_K (1,8 GB) permite desplegar el modelo en mini-PC, Raspberry Pi de gama alta o moviles con suficiente RAM, priorizando el bajo consumo de memoria sobre la calidad.
- Generacion de texto offline y privacidad: al ejecutarse completamente en local, es adecuado para procesar texto en ingles que no deba salir del dispositivo, como notas personales o borradores.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes que permiten medir el impacto de la cuantizacion en la perplejidad y la calidad de salida sobre un mismo modelo base.
- Educacion y ensenanza de LLM: sirve como ejemplo practico de como se cuantiza un modelo y se empaqueta en GGUF para su distribucion, con una tabla de tamanos y notas de calidad por variante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion:
  - Q2_K: aproximadamente 1,8 GB de pesos.
  - Q3_K_S / Q3_K_M / Q3_K_L: entre 2,0 y 2,3 GB.
  - IQ4_XS: aproximadamente 2,4 GB.
  - Q4_K_S / Q4_K_M: entre 2,5 y 2,6 GB (recomendadas por el autor por rapidez).
  - Q5_K_S / Q5_K_M: entre 2,9 y 3,0 GB.
  - Q6_K: aproximadamente 3,4 GB.
  - Q8_0: aproximadamente 4,4 GB.
  - f16: aproximadamente 8,2 GB.
- GPU recomendadas: al ser un modelo de 4B, cabe con holgura en GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 y superiores. En GPU profesionales (A100, H100) se puede ejecutar con throughput muy alto, aunque el modelo no aprovecha su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers. vLLM y TGI no estan confirmados para esta variante GGUF.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| helmsman-4b (este) | aproximadamente 4B | no disponible | AGPL-3.0 | GGUF en HF | Derivado de Qwen3, destilado con QLoRA, solo ingles |
| Qwen3-4B | aproximadamente 4B | no disponible en esta ficha | Apache-2.0 (segun familia Qwen3) | safetensors y GGUF | Modelo base de referencia, multilingue |
| Llama 3.2 3B | aproximadamente 3B | 128K (segun documentacion de Meta) | Llama 3.2 Community License | safetensors y GGUF | Alternativa de tamano similar con amplio ecosistema |
| Phi-3.5-mini | aproximadamente 3,8B | 128K (segun documentacion de Microsoft) | MIT | safetensors y GGUF | Enfoque en razonamiento y contexto largo |

Nota: los datos de contexto y licencia de los modelos comparativos provienen de su documentacion publica general y no de la informacion proporcionada en esta busqueda; verificar antes de usarlos en produccion.

## Limitaciones y advertencias

- Licencia AGPL-3.0: es una licencia copyleft fuerte que obliga a liberar el codigo fuente de las obras derivadas que se distribuyan o se ofrezcan como servicio en red. Esto puede ser incompatible con productos comerciales cerrados.
- Solo ingles: no se declara soporte para castellano ni otros idiomas, por lo que su uso en espanol producira resultados de calidad incierta.
- Ausencia de benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni similares, lo que impide evaluar su calidad frente a alternativas.
- Riesgo de alucinacion: al ser un modelo pequeno (4B) y destilado, es probable que presente alucinaciones con mayor frecuencia que modelos mayores; no se ha documentado mitigacion.
- Sesgos conocidos: no disponible; no se documenta el dataset de entrenamiento ni procesos de alineacion.
- Contexto desconocido: se desconoce la longitud de contexto soportada, lo que limita su uso en tareas de contexto largo.
- Cuantizaciones de baja calidad: las variantes Q2_K y Q3_K_M se marcan como de menor calidad; el autor advierte que las cuantizaciones ponderadas o con imatrix no estan disponibles.
- Modelo de caracter personal: las etiquetas `personal` y `on-device` sugieren un uso experimental mas que de produccion.
- Sin garantias de mantenimiento: el repositorio no presenta likes ni documentacion extensa, y la model card se limita a la informacion de cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/helmsman-4b-GGUF
- Modelo base: https://huggingface.co/sinhaankur/helmsman-4b
- Pagina de descargas del autor: https://hf.tst.eu/model#helmsman-4b-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
