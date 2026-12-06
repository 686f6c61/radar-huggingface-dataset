# mradermacher/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF

## Resumen

Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF es una cuantizacion estatica en formato GGUF del modelo applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1, un fine-tune de la familia Qwen orientado a roleplay, escritura creativa y contenido sin censura. El modelo original parte de una base Qwen de aproximadamente 27.300 millones de parametros y ha sido ajustado mediante LoRA fusionada (lora-merged) con un enfoque "heretic" que elimina las capas de rechazo y alineacion de seguridad, y con un sesgo tematico muy especifico declarado en el propio nombre del modelo. La cuantizacion la firma mradermacher, un autor prolifico de quants GGUF para llama.cpp.

El interes tecnico de esta ficha es doble: por un lado, documenta un caso de modelo de 27B cuantizado a multiples precisiones (desde Q2_K hasta Q8_0 y f16) con un suplemento multimodal mmproj, lo que permite ejecutarlo en hardware de consumo; por otro, sirve como ejemplo de modelo "uncensored" con implicaciones de licencia y de seguridad que conviene evaluar con rigor antes de cualquier uso en produccion.

La relevancia es limitada a nichos muy concretos (roleplay con SillyTavern, generacion creativa sin filtros) y el modelo no cuenta con descargas ni likes en el momento de redactar esta ficha, lo que indica una adopcion practicamente nula y ausencia de validacion por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen, tag qwen3_8 / qwen3_5); detalles exactos no disponibles |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; suplementos multimodales mmproj-f16 y mmproj-Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros mmproj separados para vision) |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un transformer decoder-only de la familia Qwen (los tags incluyen qwen3_5 y qwen3_8, sin que se especifique la correspondencia exacta con una version publica de Qwen). El modelo original es un fine-tune de applesauce33 obtenido mediante LoRA fusionada sobre una base Qwen de 27B, con un ajuste orientado a roleplay y escritura creativa sin restricciones de contenido. El tag "heretic" hace referencia a la practica de eliminar o reducir el comportamiento de rechazo del modelo base mediante entrenamiento adversarial o ablacion de direcciones de rechazo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). La model card del repositorio GGUF es una plantilla generica de cuantizacion de mradermacher y no aporta detalles sobre el entrenamiento del modelo base. La cuantizacion se ha realizado con el pipeline habitual de llama.cpp (convert_type hf, quantize_version 2, output_tensor_quantised 1), generando quants estaticos; el autor indica que no tiene previsto publicar quants ponderados/imatrix salvo peticion expresa en la seccion de discusiones.

## Capacidades

- Generacion de texto en ingles orientada a roleplay y escritura creativa.
- Conversacion multi-turno con personajes (compatible con SillyTavern segun los tags).
- Contenido sin censura: el ajuste "heretic" reduce los rechazos del modelo base ante peticiones de contenido adulto o sensible.
- Soporte multimodal declarado mediante los ficheros mmproj-f16 y mmproj-Q8_0 (proyeccion visual), aunque no se detallan las capacidades de vision concretas.
- Capacidad de razonamiento, codigo y matematicas: no documentada ni verificada en la informacion disponible; no debe asumirse.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Roleplay conversacional con personajes en local: el modelo esta disenado explicitamente para este escenario y es compatible con frontends tipo SillyTavern; los quants Q4_K_M o Q5_K_M permiten ejecutarlo en una GPU de consumo con 24 GB de VRAM.
- Escritura creativa de ficcion sin filtros: util para autores que necesitan generar narrativa adulta o temas sensibles que los modelos alineados rechazan, con la advertencia de que el contenido generado es responsabilidad del usuario.
- Prototipado de pipelines de generacion de texto en llama.cpp: los multiples niveles de cuantizacion (de Q2_K a f16) permiten medir el impacto de la precision en la calidad de salida sobre el mismo modelo.
- Experimentacion con tecnicas de "abliteracion" o "heretic": investigadores que estudien la eliminacion de comportamientos de rechazo pueden usar este modelo como caso de estudio comparativo frente a su base Qwen.
- Generacion de dialogos para videojuegos o narrativa interactiva en entornos controlados: el contexto conversacional y el ajuste a roleplay encajan con motores de dialogo de personajes no jugadores.
- Evaluacion de cuantizaciones multimodales: los ficheros mmproj permiten probar el pipeline de vision de llama.cpp con un modelo de 27B en cuantizaciones bajas.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni tareas que requieran fiabilidad factual, dado que no hay evidencia de rendimiento ni benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de calidad de roleplay, y el modelo cuenta con cero descargas y cero likes, por lo que tampoco existen evaluaciones de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano de cada quant; el repo completo ocupa 121,2 GB):
  - Q2_K: en torno a 11-12 GB.
  - Q3_K_M: en torno a 14-15 GB.
  - Q4_K_M: en torno a 17-18 GB.
  - Q5_K_M: en torno a 20-21 GB.
  - Q6_K: en torno a 23-24 GB.
  - Q8_0: en torno a 30-31 GB.
  - f16: en torno a 55-57 GB.
  - Sumar aproximadamente 0,7-1,0 GB adicionales si se usa el mmproj multimodal.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para Q4_K_M; A100 40 GB o H100 para Q8_0 y f16; configuraciones multi-GPU para f16.
- Cabe en GPU de consumo: si, hasta Q5_K_M en 24 GB; Q6_K y Q8_0 requieren 24 GB con offload parcial o GPUs profesionales.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros mmproj requieren soporte de vision en llama.cpp.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF (este) | 27,3 B | no disponible | apache-2.0 | GGUF | Fine-tune roleplay/NSFW sin censura, solo ingles, sin benchmarks |
| Modelo base Qwen de ~27B (referencia generica) | ~27 B | no disponible | depende de la version de Qwen | safetensors, GGUF | Alineado y con filtros de seguridad; rendimiento no verificado en esta ficha |
| Quants GGUF de mradermacher de otros modelos 27B | ~27 B | no disponible | segun modelo base | GGUF | Mismo pipeline de cuantizacion, distinto ajuste tematico |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Contenido explicito y potencialmente perturbador: el nombre y los tags del modelo declaran un sesgo tematico hacia contenido de vore y NSFW; no es apto para todos los publicos (tag not-for-all-audiences).
- Ausencia de alineacion de seguridad: el ajuste "heretic" elimina los rechazos, por lo que el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros; requiere supervision humana y moderacion externa.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad factual; al ser un fine-tune creativo, la probabilidad de inventar datos es alta.
- Solo ingles: no se declara soporte de castellano ni de otros idiomas.
- Contexto desconocido: no se especifica la ventana de contexto, lo que impide planificar conversaciones largas con garantias.
- Licencia apache-2.0: permite uso comercial segun los terminos de la licencia, pero el contenido generado y el cumplimiento normativo (por ejemplo, en la UE) son responsabilidad del desplegador; conviene revisar tambien la licencia del modelo base Qwen subyacente.
- Adopcion nula: cero descargas y cero likes en el momento de la ficha; sin validacion de la comunidad ni mantenimiento demostrado.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan notablemente la calidad; para roleplay se recomienda Q4_K_M o superior.
- No usar en produccion sin evaluacion previa: no hay benchmarks, ni pruebas de tool calling, ni documentacion de latencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF
- Modelo base: https://huggingface.co/applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de quants de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre tipos de quant: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
