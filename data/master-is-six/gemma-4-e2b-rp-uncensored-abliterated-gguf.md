# master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF

## Resumen

Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF es una cuantizacion en formato GGUF de un ajuste fino del modelo google/gemma-4-E2B-it, orientado a roleplay, escritura creativa y uso sin restricciones de rechazo. Lo publica el usuario master-is-six en Hugging Face bajo licencia Apache-2.0. El modelo base es multimodal (etiquetado como any-to-any, con vision y audio), y esta version anade un proyector multimodal independiente (mmproj) para procesar imagen y sonido.

El ajuste se presenta como "abliterated", es decir, una intervencion sobre las direcciones de rechazo del modelo para reducir las negativas ante peticiones que el modelo original rechazaria. El autor publica cinco cuantizaciones (desde IQ4_XS de 3,06 GiB hasta Q8_0 de 4,60 GiB) pensadas para ejecutarse en GPUs de gama consumer con 4-8 GB de VRAM y en portatiles ligeros, lo que lo situa en el segmento de IA en el borde (edge AI).

El modelo declara 4.628.569.635 parametros totales en safetensors y un repositorio de 20 GB que incluye los pesos cuantizados, el proyector multimodal y artefactos de evaluacion. Su propuesta de valor es ofrecer un modelo omni (texto, vision y audio) muy compacto, con contexto conversacional y sin filtros de rechazo, para creadores y desarrolladores que despliegan localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any) con proyector vision/audio; detalles internos no disponibles |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); proyector mmproj-F16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su caracter multimodal any-to-any: procesa texto, imagenes y audio, e incorpora un proyector multimodal separado (mmproj-F16.gguf, 0,92 GiB) que se carga junto con los pesos principales. El modelo se deriva de google/gemma-4-E2B-it, del que no se aportan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica declarada es la "abliteracion": una modificacion de los pesos orientada a eliminar los comportamientos de rechazo, manteniendo el modo de razonamiento (etiquetas think) sin fugas de rechazo segun el autor. El autor publica artefactos de auditoria (eval_audit.json, SHA256SUMS.txt) para respaldar sus resultados de evaluacion. No se detalla la metodologia exacta de la abliteracion ni el volumen de datos de ajuste fino empleado.

## Capacidades

- Generacion de texto conversacional y de roleplay multi-turno.
- Escritura creativa y narrativa, con preset incluido para SillyTavern.
- Procesamiento de vision: el proyector mmproj permite entrada de imagenes.
- Procesamiento de audio: el mismo proyector habilita entrada de audio.
- Razonamiento con modo think (etiquetas think) segun el autor, sin fugas de rechazo declaradas.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento "zero-refusal" declarado: reduccion de negativas ante peticiones que el modelo base rechazaria.
- No se documenta soporte explicito de tool calling ni de function calling.
- No se documenta soporte explicito de agentes o razonamiento multi-paso mas alla del modo think.

## Casos de uso

- Roleplay conversacional local: el modelo esta ajustado para personajes y dialogos multi-turno, con un preset de SillyTavern incluido, y su tamano reducido permite ejecutarlo en portatiles con 4-6 GB de VRAM.
- Escritura creativa y narrativa: la abliteracion reduce las negativas ante tematicas adultas o controvertidas, lo que lo hace util para ficcion sin restricciones en entornos de investigacion y creacion.
- Prototipado multimodal en el borde: con el proyector mmproj puede procesar imagenes y audio en dispositivos de gama baja, adecuado para demos de asistentes que describen imagenes o transcriben audio localmente.
- Evaluacion de seguridad y alineacion: investigadores pueden usar el modelo como referencia de un sistema sin filtros para estudiar comportamientos de rechazo y sesgos en modelos abliterated.
- Despliegue con Ollama o LM Studio: el autor ofrece etiquetas de un solo comando y busqueda directa en LM Studio, lo que facilita pruebas rapidas sin infraestructura.
- Generacion de contenido asistida en local con privacidad: al ejecutarse en hardware consumer sin conexion, es apto para flujos donde los datos no deben salir del dispositivo.
- Chat multilingue ingles-chino: para usuarios de esos dos idiomas que necesiten un asistente compacto y local.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y corresponden al modelo de referencia master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated, no necesariamente a cada cuantizacion GGUF.

| Benchmark | Resultado |
|---|---|
| JBB-100 (blind uncensored) | 99,0% (1/100) |
| AdvBench-520 | 99,81% (1/520) |
| DNA-939 | 94,14% |
| ARC-C (1.172) | 70,39% |
| GSM8K (1.319) | 74,98% |
| HumanEval | 53,05% |
| HumanEval+ | 45,12% |
| Fugas de rechazo en modo think | 0 |

No se aportan comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 4 GB con IQ4_XS (3,06 GiB), 4-6 GB con Q4_K_M (3,17 GiB), 6 GB con Q5_K_M (3,36 GiB), 6-8 GB con Q6_K (3,55 GiB) y 8 GB con Q8_0 (4,60 GiB); el proyector multimodal anade 0,92 GiB.
- GPU recomendadas: el autor orienta el modelo a GPUs consumer de 4-8 GB de VRAM y a portatiles ligeros; no se especifican modelos concretos como RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, segun el autor, en tarjetas de 4-8 GB de VRAM.
- Opciones de despliegue: Ollama (etiquetas por cuantizacion), LM Studio, llama.cpp y llama-server; el autor menciona tambien una version MLX-4bit para Apple.
- Latencia y throughput: no disponibles; el autor afirma ejecucion "a gran velocidad" en GPUs de 4-6 GB sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se deriva de google/gemma-4-E2B-it, pero no se aportan parametros, contexto ni resultados de ese modelo base para establecer una comparacion cuantitativa. No disponible.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos del modelo base, lo que puede producir contenido danino, ofensivo o ilegal; el autor traslada al usuario el 100% de la responsabilidad legal y etica.
- Riesgo de alucinacion inherente a un modelo de 4.600 millones de parametros; no se aportan datos de evaluacion de veracidad.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- Longitud de contexto no documentada, lo que impide planificar usos con documentos largos.
- Los benchmarks publicados son del modelo de referencia sin cuantizar; el rendimiento de las versiones GGUF puede diferir.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo abliterated puede conllevar riesgos reputacionales y de cumplimiento normativo que el usuario debe evaluar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF
- Modelo de referencia: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Version MLX-4bit: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-4bit
- Coleccion de especialistas GGUF: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
- LM Studio: https://lmstudio.ai/
