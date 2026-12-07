# CMSManhattan/JiRackTernaryPro_1b

## Resumen

JiRackTernaryPro_1b es un modelo de generación de texto de 1.498.744.832 parámetros (aproximadamente 1,5 mil millones) desarrollado por CMS Manhattan, organización vinculada al inventor Konstantin Vladimirovich Grabko. Se trata de un derivado de meta-llama/Meta-Llama-3.2-1B sometido a un proceso de entrenamiento con cuantización consciente (QAT) que lo lleva a un formato ternario de tipo BitNet, con pesos que toman valores en {-1, 0, +1} y que se empaquetan tras el entrenamiento para reducir drásticamente el uso de memoria.

El modelo se presenta como una alternativa ligera y optimizada para CPU y entornos de borde (edge), pensada para reducir costes de inferencia en la nube y para actuar como modelo experto dentro de sistemas RAG. La propuesta técnica se apoya en el ecosistema BitNet.cpp, que ofrece soporte de kernels I2_S_0 con instrucciones AVX2 y AVX-512, y en una ruta de despliegue basada en ONNX y en contenedores Docker con interfaz web propia.

La relevancia actual del modelo radica en su apuesta por la inferencia ternaria de bajo consumo en hardware convencional, un nicho en el que compite con propuestas como BitNet b1.58. No obstante, conviene señalar que la información pública disponible es escasa, que no se han publicado resultados de benchmarks y que la licencia es propietaria y muy restrictiva, lo que limita seriamente su adopción fuera de contextos de investigación personal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3.2 (derivado de Meta-Llama-3.2-1B) con pesos ternarios (BitNet / 1.58 bit) |
| Parametros totales | 1.498.744.832 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria (1.58 bit) empaquetada; conversión a ONNX y a GGUF; pesos FP16 durante el entrenamiento QAT |
| Idiomas soportados | en, ru, fr, de, pt, es, hi, th |
| Licencia | cms-manhattan-jirack-v1.4 (propietaria, uso personal y de investigación no comercial) |
| Formato de pesos | safetensors (repo principal); ONNX; GGUF; PT |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 1B parámetros y aplica sobre ella un esquema de cuantización ternaria inspirado en BitNet. Según la model card, el entrenamiento se realiza mediante Quantization-Aware Training (QAT): durante la fase de ajuste los pesos aprenden a operar en formato ternario aunque se almacenan en FP16, y posteriormente un script (`pack.py`) los convierte en pesos ternarios reales empaquetados. El autor indica explícitamente que no hubo preentrenamiento, sino únicamente SFT con QAT sobre el modelo base.

La innovación principal declarada es la integración con el motor BitNet.cpp, que incluye kernels I2_S_0 optimizados para instrucciones AVX2 y AVX-512, lo que permite ejecución eficiente en CPU. El flujo de producción recomendado pasa por convertir el modelo a ONNX (para el servidor Java JiRack) o a GGUF (para llama.cpp), aunque el autor afirma que el mejor rendimiento se obtiene con BitNet.cpp. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Llama 3.2 1B.
- Soporte multilingüe declarado para ocho idiomas: inglés, ruso, francés, alemán, portugués, español, hindi y tailandés.
- Capacidad de actuar como modelo experto dentro de sistemas RAG, según la descripción del autor.
- Integración con clientes de chat propios: aplicación Android con entrada de voz y cliente de escritorio para Windows 11, ambos con soporte de API de Ollama.
- Despliegue mediante contenedor Docker con interfaz web en el puerto 7869 y parámetros configurables (MAX_TOKENS, TEMPERATURE, TOP_P, INTRA_THREADS).
- Compatibilidad con el IDE de agentes de codificación JiRack, que puede integrarse con Cursor, Windsurf o Devin.
- No se documentan capacidades de visión, audio, tool calling estructurado ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Asistente conversacional en CPU sin GPU: gracias a sus pesos ternarios de 1.58 bit y a los kernels AVX2/AVX-512 de BitNet.cpp, el modelo puede ejecutarse en servidores sin acelerador gráfico, reduciendo el coste de infraestructura frente a alternativas en FP16.
- Modelo experto en pipelines RAG: el autor lo posiciona explícitamente como componente de recuperación-aumentada para responder consultas sobre dominios acotados, donde un modelo de 1,5B especializado puede bastar frente a modelos mayores.
- Despliegue en borde y dispositivos con memoria limitada: su reducido footprint permite integrarlo en entornos con poca VRAM o RAM, incluyendo clientes de escritorio y móviles mediante la aplicación Android proporcionada.
- Atención al cliente automatizada multilingüe: con soporte declarado para ocho idiomas, puede gestionar conversaciones multi-turno en inglés, ruso, francés, alemán, portugués, español, hindi y tailandés, aunque la calidad por idioma no está documentada.
- Asistencia a la codificación en local: a través del IDE de agentes JiRack y del plugin de VS Code, el modelo puede sugerir cambios de código en un flujo con revisión humana, ejecutándose localmente mediante Ollama.
- Prototipado e investigación sobre cuantización ternaria: útil para estudiar el comportamiento de modelos BitNet en tareas de generación, comparar la degradación respecto al modelo base FP16 y validar flujos QAT a ONNX o GGUF.
- Servicio interno contenerizado: el Dockerfile publicado permite levantar un endpoint HTTP con interfaz web y límites de memoria configurables (16 GB en el ejemplo), adecuado para demos internas o entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Por el tamaño (1,5B parámetros) y el formato ternario empaquetado, la huella de pesos sería del orden de unos pocos cientos de MB, pero no se confirma en la documentación.
- El ejemplo de Docker de la model card reserva 16 GB de memoria para el contenedor con el servidor ONNX, lo que sugiere que el consumo real del stack (runtime, interfaz web y buffers) es considerablemente mayor que el de los pesos.
- GPU recomendadas: no se especifican. El modelo está optimizado para CPU con AVX2 y AVX-512, por lo que no requiere GPU.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, pero no hay datos oficiales de VRAM ni de rendimiento en GPU.
- Opciones de despliegue: BitNet.cpp (recomendado por el autor), ONNX Runtime con el servidor Java JiRack, llama.cpp vía GGUF, Ollama (soportado por los clientes de chat) y Docker con la imagen `cmsmanhattan/jirack_ternaty_pro_1b:latest`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JiRackTernaryPro_1b | 1,5B | No disponible | Ternaria 1.58 bit, ONNX, GGUF | Propietaria (cms-manhattan-jirack-v1.4) | Hugging Face, Docker |
| meta-llama/Meta-Llama-3.2-1B | 1,24B | 128k (según model card oficial del base) | FP16, INT8, INT4 | Llama 3.2 Community License | Hugging Face |
| BitNet b1.58 (Microsoft Research) | 0,7B / 1,3B / 3B (variantes publicadas) | No disponible | Ternaria 1.58 bit | MIT (código de referencia) | GitHub, Hugging Face |

La comparación con el modelo base es la más directa: JiRackTernaryPro_1b añade la ruta ternaria y el ecosistema de despliegue propio, pero no publica métricas que permitan cuantificar la degradación respecto a Llama 3.2 1B en FP16. Frente a BitNet b1.58 de Microsoft, la diferencia clave es la licencia: la propuesta de Microsoft es abierta, mientras que la de CMS Manhattan es propietaria y restringe el uso comercial.

## Limitaciones y advertencias

- Licencia propietaria: solo se permite uso personal y de investigación no comercial. Cualquier uso comercial requiere licencia escrita, con precios indicados por el autor (aproximadamente 36 USD por usuario y año en la modalidad Enterprise y 12 USD por usuario y año en la privada).
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad, lo que impide evaluar la degradación frente al modelo base.
- Riesgo de alucinación inherente a un modelo de 1,5B, agravado por el proceso de cuantización ternaria, que puede degradar la coherencia en tareas complejas.
- Longitud de contexto no documentada: no se puede confirmar si conserva los 128k tokens del modelo base ni cómo afecta la cuantización a contextos largos.
- Idiomas declarados sin evaluación: la calidad en ruso, hindi o tailandés no está verificada y podría ser muy inferior a la del inglés.
- El modelo se entrenó solo con SFT (QAT), sin preentrenamiento adicional ni RLHF/DPO documentados, lo que limita el alineamiento y el seguimiento de instrucciones complejas.
- Ecosistema muy dependiente de herramientas propietarias del autor (servidor ONNX Java, IDE JiRack, clientes de chat), lo que dificulta la integración con stacks estándar.
- La model card contiene afirmaciones comerciales y de patente pendiente sin verificación independiente; conviene tratarlas con cautela.
- El repositorio ocupa 16,1 GB, muy por encima de lo esperable para 1,5B parámetros en formato ternario, lo que sugiere la inclusión de múltiples artefactos (ONNX, PT, GGUF) y complica su manejo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CMSManhattan/JiRackTernaryPro_1b
- Sitio oficial de CMS Manhattan: http://www.cmsmanhattan.com
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3.2-1B
- Demo en Spaces: https://huggingface.co/spaces/CMSManhattan/JiRack-2B-Chat
- Cliente Android (APK): https://huggingface.co/kgrabko/JiRackTernary_1b/resolve/main/app-release.apk
- Cliente de escritorio Windows 11: https://huggingface.co/kgrabko/JiRackTernary_1b/resolve/main/jirack-chat.zip
- IDE de agentes JiRack (versión de prueba): https://huggingface.co/CMSManhattan/JiRackDeltaNet_27b/resolve/main/jirack_ide.zip
- IDE de agentes JiRack (versión final): https://huggingface.co/CMSManhattan/JiRackDeltaNet_27b/resolve/main/jirack_ide_final.zip
- Plugin de VS Code: https://huggingface.co/spaces/CMSManhattan/README/blob/main/jirack-agent-0.9.0.vsix
- JiRack Harness: https://huggingface.co/spaces/CMSManhattan/README/resolve/main/windows_v11.zip
- Modelo gratuito de codificación JiRack Coder 7B: https://huggingface.co/CMSManhattan/JiRackCoderQwen_7b
- JiRack 10B (RAG, licencia enterprise): https://huggingface.co/CMSManhattan/JiRack_10b
- JiRack Coder 32B: https://huggingface.co/CMSManhattan/JiRackCoderReasoing_32b
- JiRack Coder 14B: https://huggingface.co/CMSManhattan/JiRackCoderReasoing_14b
- JiRack Coder 8B: https://huggingface.co/CMSManhattan/JiRackCoderReasoing_8b
