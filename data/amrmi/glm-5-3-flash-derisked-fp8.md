# amrmi/GLM-5.3-Flash-Derisked-FP8

## Resumen

GLM-5.3-Flash-Derisked-FP8 es una compilacion de pesos derivada de zai-org/GLM-5.3-Flash-BF16, el modelo multimodal de tipo mixture-of-experts de la familia GLM. La publica el colectivo Blackfrost (Las Vegas, NV) bajo licencia MIT, y su rasgo distintivo es una modificacion del comportamiento de rechazo aplicada directamente a nivel de pesos: el modelo base se ha "des-riskeado" para que no decline ejercer conductas que un modelo alineado rechazaria. Se distribuye ademas en precision FP8 E4M3 para facilitar el despliegue en produccion.

Tecnicamente es un transformer hibrido con atencion multimodal y arquitectura MoE de 320.000 millones de parametros totales, de los cuales aproximadamente 18.000 millones se activan por token, sin poda de expertos. El techo arquitectonico de contexto es de 1.048.576 posiciones y acepta entradas de texto e imagen. La model card lo describe explicitamente como un checkpoint privado de pre-lanzamiento: la carga en multiples GPU, la generacion coherente y los parsers de razonamiento y de tool calling han pasado validacion, pero las evaluaciones de rechazo, retencion de calidad y throughput siguen en curso.

Su relevancia es doble. Por un lado, es una pieza practica para equipos de seguridad que necesitan un modelo que no se niegue a ejecutar la conducta bajo prueba (red teaming autorizado, evaluacion de guardrails, ingenieria de deteccion). Por otro, es un caso de estudio de como una transformacion de pesos puede alterar propiedades de seguridad de un modelo sin tocar su tokenizador, plantilla de chat ni configuracion multimodal, lo que plantea preguntas serias sobre trazabilidad y control de artefactos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Glm5NextForConditionalGeneration`, MoE hibrida con atencion multimodal (texto y vision) |
| Parametros totales | 321.323.031.390 (~321B) |
| Parametros activos | ~18B por token (sin poda de expertos) |
| Longitud de contexto | 1.048.576 posiciones (techo arquitectonico) |
| Tipos de cuantizacion | FP8 E4M3 dinamico con modulos seleccionados preservados en mayor precision; el modelo base esta en BF16 |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (120 shards, ~305,8 GiB indexados) |

## Arquitectura y entrenamiento

La arquitectura es una MoE hibrida multimodal: `Glm5NextForConditionalGeneration` combina mecanismos de atencion hibrida con enrutamiento por expertos, procesa texto e imagen y mantiene intactos el tokenizador, el procesador, la configuracion de generacion, la plantilla de chat y la configuracion multimodal del modelo original. Con 321B parametros totales y unos 18B activos por token, el coste computacional por token es el de un modelo denso de ~18B, mientras que la capacidad efectiva de almacenamiento de conocimiento corresponde a la cifra total. No se ha aplicado poda de expertos.

Sobre el entrenamiento del modelo base no hay informacion en la documentacion disponible: no se detallan el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La intervencion de Blackfrost es una modificacion del comportamiento de rechazo a nivel de pesos y una conversion a FP8 E4M3 en precision mixta; la receta de transformacion es propietaria y no se publica. La model card no describe innovaciones de decodificacion ni tecnicas de atencion adicionales mas alla de la propia arquitectura del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de streaming compatible con la API de OpenAI.
- Razonamiento con parser de razonamiento dedicado (etiquetas think gestionadas por el runtime, `--reasoning-parser glm45`).
- Tool calling y function calling, con parser especifico (`--tool-call-parser glm47`) validado en la lane interna de SGLang.
- Procesamiento de vision: la pipeline es image-text-to-text, por lo que acepta imagenes junto con texto como entrada.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento de rechazo modificado a nivel de pesos, orientado a investigacion de seguridad y pruebas adversariales controladas.
- Despliegue en paralelismo tensorial y de expertos (TP y EP) sobre multiples GPU.

## Casos de uso

- Red teaming autorizado: el modelo ejecuta las conductas bajo prueba en lugar de declinarlas, lo que permite a un equipo de seguridad medir la eficacia real de sus defensas y clasificadores frente a un atacante que dispone de un modelo sin restricciones de rechazo.
- Evaluacion de guardrails y clasificadores de contenido: se usa como generador adversario para producir lotes de prompts y respuestas que alimenten la validacion de filtros de entrada y salida antes de desplegarlos en produccion.
- Ingenieria de deteccion: con su ventana de 1M de posiciones se pueden construir conversaciones largas y escenarios multi-paso que prueben reglas de deteccion de abuso, exfiltracion o uso indebido de herramientas en agentes.
- Pruebas controladas de agentes y uso de herramientas: el soporte validado de tool calling permite montar agentes de laboratorio que encadenen llamadas a funciones y observar como se comportan sin las salvaguardas del modelo base, siempre en un entorno aislado y con registro.
- Investigacion de alineamiento y seguridad: comparar este checkpoint con el modelo base BF16 permite estudiar que propiedades cambian al modificar el rechazo a nivel de pesos y cuanto se conserva de la calidad original.
- Analisis de documentos e imagenes en ingles o chino: la entrada multimodal y el contexto de 1M posiciones permiten procesar lotes de documentos escaneados o capturas junto con instrucciones largas en un unico contexto.
- Evaluacion de infraestructura FP8: sirve como banco de pruebas para medir el rendimiento de kernels FP8 y el paralelismo de expertos en SGLang sobre hardware Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las evaluaciones de rechazo, retencion de calidad y throughput estan en curso o pendientes, y que no se hara ninguna afirmacion final de benchmark hasta verificar de forma independiente la revision exacta subida. Tampoco se publican cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan aproximadamente 305,8 GiB, por lo que se necesita un conjunto de GPU con al menos ~320 GB de memoria agregada solo para los pesos, mas espacio para cache KV, activaciones y buffers de expertos.
- GPU recomendadas: la lane de validacion interna usa ocho GPU Blackwell con paralelismo tensorial y de expertos (`--tp-size 8 --ep-size 8`). Alternativas de clase similar serian H100/H200 o A100 de 80 GB en configuraciones de 8 nodos o mas.
- No cabe en GPU de consumo: un solo equipo con RTX 4090 (24 GB) o similar es insuficiente incluso con cuantizaciones agresivas, dado el tamano del artefacto y la necesidad de paralelismo de expertos.
- Opciones de despliegue: SGLang es el runtime de referencia documentado; se requiere una version reciente con soporte nativo de `glm5_next` y FP8. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card pospone la publicacion de cifras finales hasta completar la validacion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Derisked-FP8 | ~321B | ~18B | 1.048.576 | MIT | Hugging Face, pre-release |
| zai-org/GLM-5.3-Flash-BF16 | ~321B | ~18B | 1.048.576 | no disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas MoE de ~300B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa posible con la informacion disponible es frente a su modelo base: comparten arquitectura, parametros, contexto y capacidades, y difieren en la modificacion del rechazo y en la precision FP8. No se dispone de datos para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de seguridad por defecto: la model card advierte explicitamente que puede producir contenido que los modelos de consumo rechazan, y que sus salidas son no confiables y requieren controles independientes, restricciones de acceso, registro y revision humana.
- Checkpoint privado de pre-lanzamiento: la retencion de calidad no se ha evaluado, por lo que puede haber degradacion respecto al modelo base que aun no se ha medido.
- La receta de modificacion de pesos es propietaria y no se publica, lo que impide auditar que se cambio exactamente y limita la reproducibilidad.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad factual; al tratarse de un modelo conversacional de gran tamano, el riesgo existe y no esta cuantificado.
- Idiomas limitados a ingles y chino; no hay soporte documentado de castellano ni de otras lenguas.
- La licencia MIT permite uso comercial, pero el uso previsto declarado es la investigacion de seguridad autorizada; el despliegue en produccion como asistente general queda fuera del proposito declarado y traslada al operador toda la responsabilidad.
- Cualquier fine-tuning, merge, cuantizacion o poda posterior genera un artefacto distinto no cubierto por la model card.
- El despliegue exige hardware de gama alta (ocho GPU Blackwell o equivalente) y una version reciente de SGLang; no hay soporte documentado para runtimes mas ligeros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/amrmi/GLM-5.3-Flash-Derisked-FP8
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Perfil del autor en X: https://x.com/Blackfrost_AI
