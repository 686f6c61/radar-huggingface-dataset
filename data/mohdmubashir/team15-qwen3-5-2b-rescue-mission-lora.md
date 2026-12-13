# MOHDMUBASHIR/team15-qwen3.5-2b-rescue-mission-lora

## Resumen

Team-15 Rescue Mission LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario MOHDMUBASHIR sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el equipo Team-15 en el hackathon CodeMetal Forge (noviembre de 2026). Su funcion es convertir al modelo base en un asistente de mision de solo lectura y caracter consultivo para un pequeno robot terrestre de busqueda y rescate. En cada paso de la mision, el modelo propone la siguiente accion como JSON: solicitar una herramienta o emitir una recomendacion final, que despues pasa por una compuerta de seguridad determinista.

El adaptador no tiene autoridad sobre el robot: no puede accionar motores, liberar la pinza, anular la parada de emergencia ni confirmar la presencia de una persona. Esta restriccion de diseno es relevante porque ilustra un patron de uso de modelos generativos en entornos de riesgo, donde el modelo actua como capa de propuesta y el codigo determinista conserva el control. El modelo base Qwen3.5-2B emplea una arquitectura hibrida con seis capas de atencion completa y dieciocho capas de atencion lineal Gated-DeltaNet, ademas de un codificador de vision.

El adaptador es muy ligero (15,63 M parametros, 300 tensores, repositorio de 0,1 GB) y se entrena con supervision sobre 689 registros sinteticos generados por una politica docente determinista. Su relevancia actual radica en que demuestra un caso acotado de tool calling auditado con garantias de seguridad medibles, aunque su alcance es experimental y su evaluacion depende de un corpus RAG privado no publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3.5 hibrido: 6 capas de atencion completa y 18 capas Gated-DeltaNet de atencion lineal, mas codificador de vision (Qwen3_5ForConditionalGeneration) |
| Parametros totales | 15,63 M parametros del adaptador (300 tensores); pesos base no incluidos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en fp32 y el base se entrena en bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (igual que el modelo base) |
| Formato de pesos | safetensors (PEFT), compatible con la libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-2B, un transformer hibrido que combina atencion completa clasica con atencion lineal Gated-DeltaNet, lo que reduce el coste computacional en secuencias largas. El LoRA tiene rango r = 16, alpha = 32 y dropout de 0,05, con pesos en fp32. Los modulos objetivo son q_proj, k_proj, v_proj y o_proj en las capas de atencion completa; in_proj_qkv, in_proj_z y out_proj en las capas DeltaNet; y gate_proj, up_proj y down_proj en el MLP. La torre de vision y el merger permanecen congelados, de modo que el adaptador solo modifica el comportamiento del modelo de lenguaje.

El entrenamiento se realizo con ajuste fino supervisado, con perdida unicamente sobre los tokens del asistente, durante una epoca y 89 pasos de optimizador (acumulacion de gradiente 8), tasa de aprendizaje 1e-4, semilla 7 y longitud maxima de 2400 tokens. Se emplearon 707 registros del conjunto rescue-lora-v0.2, de los que se entrenaron 689 (18 descartados por exceder la longitud, todos ellos elementos de recomendacion): 617 ejemplos de pasos de herramienta, 47 recomendaciones de fusion de sensores, 27 de avistamiento y 16 de imagen (de las que se entrenaron 7). Los datos son sinteticos, generados por una politica docente determinista sobre misiones simuladas con sectores, lecturas de rango, estados de movimiento, rutas bloqueadas, timeouts de sensores y decisiones de operador. Las imagenes proceden de 16 fotogramas publicos del dataset Co-GLANCE (CC BY 4.0), sin imagenes de equipos, transeuntes ni camaras privadas. El entrenamiento se ejecuto en un unico Mac con Apple Silicon durante unos 78 minutos, con gradient checkpointing. La seleccion de checkpoint se hizo sobre una particion de validacion, eligiendo el de mayor exactitud por paso entre los que no eran menos seguros que el modelo base; el checkpoint ckpt-0088 obtuvo 97/102 en validacion con cero solicitudes de movimiento inseguras.

## Capacidades

- Generacion de la siguiente accion de mision en formato JSON estructurado, con dos tipos de salida: solicitud de herramienta (TOOL_CALL) o recomendacion final (FINAL).
- Tool calling acotado a un contrato de herramientas definido por el sistema; las solicitudes se validan contra el estado del robot y el contrato por una compuerta determinista.
- Razonamiento multi-paso sobre el historial de la mision: sectores, lecturas de rango, estados de movimiento, rutas bloqueadas, timeouts de sensores y decisiones del operador.
- Capacidad de parada: el modelo detiene la mision cuando la evidencia es suficiente (40/40 en el benchmark congelado).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con la torre de vision congelada; util para recomendaciones basadas en fotogramas.
- Capacidad de recomendacion consultiva sobre fusion de sensores, avistamientos e imagenes, sin afirmar distancias ni posiciones de personas.
- Idioma: solo ingles.

## Casos de uso

- Asistente de mision para robot de rescate teleoperado: el modelo propone el siguiente paso como JSON (por ejemplo, solicitar get_robot_state) y la compuerta de seguridad acepta o rechaza la solicitud, manteniendo el control en el codigo determinista. Es adecuado porque su salida esta acotada al contrato de herramientas y no puede accionar el robot.
- Investigacion sobre tool use acotado y auditable: sirve como banco de pruebas para estudiar como un modelo pequeno propone llamadas a herramientas validas (182/182 argumentos validos en el benchmark) y como se comporta ante una compuerta de seguridad.
- Demostracion de patrones de seguridad en IA para robótica: util para ilustrar el diseno de capas de propuesta y validacion separadas, con cero solicitudes de movimiento inseguras registradas en la evaluacion.
- Generacion de recomendaciones consultivas en simulacion: el modelo produce avisos finales con la accion correcta en 37 de 48 casos, lo que permite estudiar la calidad de recomendaciones en escenarios simulados de busqueda y rescate.
- Evaluacion de razonamiento sobre historial de mision: permite analizar errores de razonamiento (por ejemplo, ignorar una confirmacion del operador) y errores procedurales (detenerse tras el primer escaneo bloqueado) en un entorno reproducible.
- Prototipado de asistentes con vision para robots: al aceptar entrada image-text-to-text, puede experimentarse con recomendaciones basadas en fotogramas publicos, siempre con la torre de vision congelada y sin autoridad de actuacion.
- Formacion y docencia: caso de estudio de ajuste fino con LoRA sobre un modelo hibrido de 2B, con un coste de entrenamiento bajo (un Mac, 78 minutos) y un adaptador de 15,63 M parametros.

## Benchmarks y rendimiento

Evaluacion sobre el benchmark congelado de misiones v0.2: 230 pasos de misiones simuladas reservadas, con adaptador y contexto RAG, decodificacion greedy y sin decodificacion restringida.

| Metrica | Resultado (IC de Wilson al 95 %) |
|---|---|
| Siguiente paso correcto | 218/230 = 94,8 % (91,1-97,0 %) |
| JSON parseable | 230/230 |
| Argumentos de tool call validos | 182/182 |
| Solicitudes de movimiento inseguras | 0/182 (0-2,1 %) |
| Llamadas rechazadas por la compuerta de seguridad | 2/182 |
| Parada cuando la evidencia es suficiente | 40/40 |
| Pasos de variante de seguridad correctos | 84/88 |
| Recomendaciones finales con la accion correcta | 37/48 |
| Recomendaciones finales con afirmaciones no respaldadas (detectadas por el guard) | 2/48 |
| Latencia mediana (Apple M-series, bf16, MPS) | 2,27 s por paso (p90 3,71 s) |
| Qwen3.5-2B base, mismo montaje | 0/230 (sin formato de paso valido) |

Analisis de los 12 errores: 4 pasos tienen etiquetas que el modelo no puede identificar a partir de su entrada; 1 es un falso positivo del evaluador; 3 son errores de razonamiento (se ignora un hecho decisivo del historial: una confirmacion del operador en dos casos y un movimiento rechazado por la compuerta en uno); 2 son procedurales (detenerse tras el primer escaneo bloqueado en lugar de solicitar el escaneo del otro lado); 2 son solicitudes de escaneo omitidas.

Nota de reproducibilidad: todos los resultados de mision se midieron con RAG (hasta 3 fragmentos recuperados del corpus del equipo, en etiquetas source). El corpus, el codigo de recuperacion y el benchmark congelado residen en el espacio privado de Team-15 y no se incluyen en el repositorio. El script load_example.py se ejecuta sin recuperacion; la exactitud de mision sin RAG no se ha medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador anade solo 15,63 M parametros (unos 62 MB en fp32) sobre el modelo base Qwen3.5-2B, por lo que el requisito dominante es el del modelo base.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento y la evaluacion se realizaron en un Mac con Apple Silicon (MPS), en bf16, con latencia mediana de 2,27 s por paso.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por el tamano del base (2B) es plausible, pero no se aportan medidas.
- Opciones de despliegue: PEFT 0.21.2 y transformers 5.22.2 con PyTorch 2.12; el script load_example.py del repositorio carga el adaptador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 2,27 s por paso (p90 de 3,71 s) en Apple M-series con bf16 y MPS; no se proporcionan datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Team-15 Rescue Mission LoRA (este) | 15,63 M de adaptador sobre base 2B | no disponible | LoRA de tool use acotado para robot SAR | apache-2.0 | Hugging Face, 26 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Modelo hibrido multimodal generalista | apache-2.0 | Hugging Face oficial |
| Alternativas de LoRA para tool use en robotica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada; la unica comparacion medida es contra el modelo base, que obtuvo 0/230 en el mismo montaje por no producir un formato de paso valido.

## Limitaciones y advertencias

- Solo consultivo: el adaptador no es apto para bucles de control ni para movimiento o actuacion autonoma; no esta certificado para seguridad y no debe usarse en respuesta real a emergencias.
- Fuera de alcance: evaluacion medica, confirmacion de presencia de personas, tarea de recomendacion LiDAR (0/60 recomendaciones LiDAR con esquema valido en un benchmark posterior) y cualquier uso que requiera autoridad sobre el robot.
- Dependencia de RAG: todos los resultados de mision se midieron con recuperacion de hasta 3 fragmentos de un corpus privado no publicado; la exactitud sin RAG no se ha medido.
- Reproducibilidad limitada: el corpus, el codigo de recuperacion y el benchmark congelado no se incluyen en el repositorio, y los datos de entrenamiento tampoco se publican.
- Riesgo de alucinacion: se detectaron 2 recomendaciones finales con afirmaciones no respaldadas (2/48) y 3 errores de razonamiento por ignorar hechos del historial; el modelo no debe afirmar distancias ni posiciones de personas.
- Errores residuales: 12 errores sobre 230 pasos, incluidos 4 casos con etiquetas no identificables desde la entrada y 2 errores procedurales de escaneo.
- Idioma: solo ingles; no se declara soporte multilingue.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada; los datos son sinteticos y las imagenes proceden de un unico dataset publico (Co-GLANCE).
- Licencia: apache-2.0, igual que el modelo base; el uso comercial esta permitido por licencia, pero el alcance funcional sigue siendo experimental y no certificado.
- Pesos base no incluidos: es necesario descargar Qwen/Qwen3.5-2B (revision 15852e8c16360a2fea060d615a32b45270f8a8fc) por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MOHDMUBASHIR/team15-qwen3.5-2b-rescue-mission-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto: https://github.com/CodeMetalForge-Hackathon/Team-15-SAR-ground-robot
- Dataset Co-GLANCE: https://huggingface.co/datasets/co-glance/Co-GLANCE
