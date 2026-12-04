# bartowski/Sico-GUI-0.8B-GGUF

## Resumen
Sico-GUI-0.8B es un modelo vision-language (imagen-texto a texto) desarrollado por Microsoft y disenado como agente de interfaz grafica para Android. Se obtiene mediante fine-tuning de Qwen3.5-0.8B y su funcion es leer capturas de pantalla del telefono junto con una tarea y un historial de pasos, para responder con razonamiento, un resumen del paso y una unica accion estructurada (tap, type, scroll o navigate). Con ello permite completar tareas en el dispositivo de extremo a extremo.

El checkpoint original cuenta con aproximadamente 752 millones de parametros (etiquetado como 1B en la model card de origen) y esta publicado bajo licencia MIT, lo que facilita su integracion en productos comerciales. La ficha que nos ocupa es la version cuantizada en formato GGUF publicada por bartowski, que permite ejecutar el modelo con llama.cpp en hardware modesto, incluidos dispositivos moviles o equipos sin GPU dedicada.

Su relevancia actual reside en la combinacion de tres factores: es multimodal (procesa imagenes con el fichero mmproj), esta especializado en computer-use sobre Android y su tamano reducido lo hace viable para inferencia local. Esto lo convierte en una pieza util para automatizacion de pruebas de aplicaciones moviles, asistentes de accesibilidad y pipelines de agentes que operan sobre interfaces reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (vision-language), fine-tune de Qwen3.5-0.8B |
| Parametros totales | 752.393.024 (checkpoint safetensors); la model card de origen indica 1B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_1, Q4_K_L, Q4_0, Q4_K_M, IQ4_NL, Q4_K_S, IQ4_XS |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones generadas con llama.cpp b12969, imatrix); requiere fichero mmproj para entrada de imagen |

## Arquitectura y entrenamiento
El modelo base es Qwen3.5-0.8B, un transformer decoder-only, sobre el que Microsoft aplica un fine-tuning orientado a agentes GUI. La variante Sico-GUI anade capacidad de vision para interpretar capturas de pantalla de Android y genera una salida estructurada compuesta por razonamiento, resumen del paso y una accion unica en formato tap, type, scroll o navigate. El prompt emplea el formato ChatML con etiquetas think para el bloque de razonamiento, y dispone de una plantilla especifica para definiciones de herramientas (tool calling) con llamadas en XML.

La publicacion de bartowski no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Las cuantizaciones se han generado con llama.cpp release b12969 aplicando imatrix, lo que mejora la calidad de los pesos cuantizados respecto a una cuantizacion estandar. No se indica el uso de decodificacion especulativa.

## Capacidades
- Generacion de texto y razonamiento guiado por etiquetas think, con salida de resumen del paso antes de la accion.
- Comprension de imagenes (capturas de pantalla) en combinacion con texto, siempre que se cargue el fichero mmproj correspondiente.
- Emision de acciones estructuradas de interfaz: tap, type, scroll y navigate, una por paso.
- Soporte de tool calling / function calling mediante plantilla ChatML con bloques XML de definicion y llamada de funciones.
- Operacion como agente multi-paso: consume un historial de pasos previos para decidir la siguiente accion.
- Capacidad multilingue limitada al ingles (idioma declarado en la model card).
- No dispone de modo audio ni de otras modalidades adicionales segun la informacion disponible.

## Casos de uso
- Automatizacion de pruebas de aplicaciones Android: el modelo recibe capturas de pantalla del emulador o dispositivo y emite acciones concretas, permitiendo construir suites de test end-to-end que navegan la interfaz sin scripts fragiles.
- Asistentes de accesibilidad movil: dado que interpreta la pantalla y propone acciones, puede integtrarse en herramientas que guian a usuarios con dificultades visuales o motoras paso a paso.
- Agentes de computer-use en pipelines de automatizacion: al soportar tool calling y salida estructurada, encaja en orquestadores que encadenan multiples pasos sobre apps reales.
- Prototipado rapido en local: con cuantizaciones de 0,46 a 0,81 GB, permite experimentar con un agente GUI en portatiles sin GPU dedicada mediante llama.cpp u Ollama.
- Investigacion en agentes multimodales: su tamano reducido y licencia MIT lo hacen adecuado para ablaciones y estudios comparativos en entornos academicos.
- Despliegue en el propio dispositivo: al caber en memoria de moviles de gama media-alta, posibilita asistentes on-device que no envian capturas de pantalla a la nube, reduciendo riesgos de privacidad.
- Generacion de datos sinteticos de interaccion: puede producir trayectorias de acciones sobre pantallas para entrenar o evaluar otros agentes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: entre 0,5 y 0,9 GB para los pesos cuantizados (Q4_K_M ~0,51 GB, Q8_0 ~0,81 GB, bf16 ~1,52 GB); a esto se suma el fichero mmproj y el coste de procesar imagenes, por lo que conviene reservar al menos 2-3 GB en total.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060/4060 en adelante ofrecen margen holgado. En entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas de VRAM, y tambien en CPU y en Apple Silicon.
- Opciones de despliegue: llama.cpp (version b12969 o superior para compatibilidad con las cuantizaciones), Ollama, y cualquier runtime que soporte GGUF con vision (requiere cargar mmproj). vLLM y TGI no estan confirmados para esta variante GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-0.8B (esta ficha) | ~752 M | no disponible | Imagen-texto a texto (GUI Android) | MIT | GGUF en HF |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Texto | no disponible | HF |
| Modelos GUI-agent de mayor tamano | no disponible | no disponible | Vision-language | variable | variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta garantizado.
- Es un modelo especializado en Android y en tareas GUI: fuera de ese dominio su calidad como modelo de texto general sera limitada en comparacion con su base.
- Riesgo de alucinacion en la interpretacion de pantallas y en la eleccion de acciones, especialmente con interfaces no vistas durante el entrenamiento.
- La salida esta restringida a una accion por paso, lo que puede ralentizar tareas largas y aumentar la acumulacion de errores.
- Requiere el fichero mmproj para procesar imagenes; sin el, la capacidad multimodal no funciona.
- No se han publicado benchmarks ni detalles de entrenamiento, lo que dificulta evaluar su robustez en produccion.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base Qwen3.5-0.8B antes de un despliegue comercial.
- El uso de capturas de pantalla implica tratamiento de datos potencialmente sensibles; en produccion debe considerarse el cumplimiento de privacidad y el almacenamiento local.

## Enlaces
- Repositorio GGUF: https://huggingface.co/bartowski/Sico-GUI-0.8B-GGUF
- Modelo base original: https://huggingface.co/microsoft/Sico-GUI-0.8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b12969: https://github.com/ggml-org/llama.cpp/releases/tag/b12969
- Cuantizacion Q4_K_M: https://huggingface.co/bartowski/Sico-GUI-0.8B-GGUF/blob/main/Sico-GUI-0.8B-Q4_K_M.gguf
