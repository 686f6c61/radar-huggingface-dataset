# hasnate/qwen3.5-4b-partcraft-cad

## Resumen

PartCraft v2 es un ajuste fino de Qwen3.5-4B, desarrollado por hasnate, especializado en generar programas ejecutables de CadQuery (CAD programático basado en Python) a partir de peticiones en lenguaje natural orientadas a impresión 3D. El modelo no responde con texto libre: opera dentro de un bucle de agente con dos herramientas, `build(program)` y `edit(old, new)`, y debe invocar `build` antes de emitir una respuesta final, de modo que toda respuesta entregada corresponde a un programa que ya se ha ejecutado en el kernel de OpenCascade.

El modelo resuelve un problema concreto: los LLM generalistas escriben código de CAD que parece plausible pero no compila ni produce sólidos válidos. El ajuste se realizó sobre 2.578 transcripciones curadas de bucle de agente en las que cada programa aceptado superó un embudo de ejecución, medición y laminado. Con 4.205.751.296 parámetros y una ventana de entrenamiento de 24.576 tokens, el checkpoint se distribuye en GGUF (Q8_0 y Q4_K_M) y está pensado para servirse con llama.cpp.

Su relevancia es doble: demuestra que un modelo de 4B puede superar en 50,7 puntos porcentuales la tasa de ejecución de su base en una tarea de código verificable, y lo hace con una licencia Apache-2.0 y pesos abiertos, lo que permite desplegarlo en hardware de consumo. La contrapartida es que el modelo es inútil fuera de su arnés: una chat completion de un solo turno queda fuera de su formato de entrenamiento y rinde mucho peor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-4B), ajuste LoRA fusionado |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 24.576 tokens en entrenamiento; servido con `-c 49152` en la receta del autor |
| Tipos de cuantizacion | GGUF Q8_0 (4,48 GB) y Q4_K_M (2,74 GB) |
| Idiomas soportados | Inglés (único idioma declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (exportado con llama.cpp `--no-mtp`); se incluyen `chat_template.jinja`, tokenizer, `config.json` y `generation_config.json` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso con vocabulario de aproximadamente 248.000 tokens. Sobre ese backbone se aplicó un LoRA con r=32, alpha=64 y todas las capas lineales, sobre una base cuantizada a 4 bits, durante 2 épocas con 24.576 tokens de contexto. El corpus son 2.578 transcripciones curadas de bucle de agente (6.641 objetivos de entrenamiento), donde cada programa aceptado pasó el mismo embudo de ejecutar, medir y laminar que se usa en la evaluación. Las filas que excedían el presupuesto de contexto se descartaron enteras en lugar de truncarse, para no romper la estructura del transcript.

La innovación técnica principal no está en la arquitectura sino en el formato: el modelo aprende a intercalar llamadas a `build` y `edit` con el razonamiento, y a condicionar su siguiente acción al veredicto del kernel CAD. Para el entrenamiento se implementó una entropía cruzada por trozos (chunked cross-entropy) que evita materializar el tensor completo de logits del vocabulario de 248k. El adaptador se fusionó solo en la parte de texto (sin torre de visión) y se exportó a GGUF verificando 32 bloques antes de cuantizar. La evaluación se realiza sin juez LLM: el programa se ejecuta en un subproceso, el sólido resultante se mide (estanqueidad, caja envolvente, volumen) y un perfil fijado de PrusaSlicer decide si es imprimible.

## Capacidades

- Generación de código CadQuery ejecutable a partir de descripciones en inglés de piezas para impresión 3D.
- Uso de herramientas en bucle de agente: `build(program)` ejecuta un programa completo y devuelve el veredicto del kernel; `edit(old, new)` reemplaza un fragmento y reconstruye.
- Razonamiento iterativo condicionado a errores del kernel CAD (corrección de API, geometría y cotas tras un fallo).
- Modo thinking activable, empleado en la configuración de referencia de la evaluación.
- Generación de piezas con cotas explícitas cuando la petición las incluye (casos "dimensioned" del banco de evaluación).
- Cumplimiento de restricciones de fabricación: el modelo aprende a producir geometría que lamina bajo un perfil de PrusaSlicer con cama de 250 x 210 x 210 mm.
- No soporta visión: el checkpoint es solo texto, sin pesos de torre visual.
- No soporta tool calling genérico fuera de las dos herramientas del arnés, ni ensamblajes multicuerpo.

## Casos de uso

- Generación de piezas paramétricas para impresión 3D: el usuario describe una pieza en inglés ("un tapón abierto para escritorio", "un separador redondo para un tornillo de 5 mm") y el modelo produce un programa CadQuery que se ejecuta y se lamina dentro del bucle, devolviendo solo geometría que ya ha pasado el filtro.
- Automatización de prototipado en talleres y laboratorios: integrado en un pipeline que recibe la petición, ejecuta `build`, mide el sólido y entrega el STL al slicer, reduciendo el ciclo de iteración manual sobre CadQuery.
- Asistente de corrección de scripts CAD: dado un programa CadQuery que falla, el modelo usa `edit` para sustituir el fragmento problemático y reconstruir, aprovechando su entrenamiento sobre transcripciones de corrección.
- Generación de geometría con cotas verificables: en peticiones que incluyen dimensiones (diámetros, alturas, tolerancias), el modelo incorpora esas cotas al programa, lo que permite validación automática contra el modelo medido.
- Docencia y formación en CAD programático: sirve como generador de ejemplos ejecutables de CadQuery para cursos, con la ventaja de que cada ejemplo ha pasado una comprobación de solidez antes de mostrarse.
- Evaluación comparativa de modelos de código: su banco congelado de 150 casos y su protocolo de ejecución reproducible permiten medir modelos de código en una tarea verificable, no solo por similitud textual.
- Despliegue local en estaciones de trabajo: con 4,48 GB en Q8_0 y servicio vía llama.cpp, cabe en GPU de consumo y permite iterar sin coste de API por consulta.

## Benchmarks y rendimiento

Banco congelado de 150 casos (79 informales, 71 con cotas), disjunto de los prompts de entrenamiento. GGUF Q8_0, thinking activado, temperatura 0,6 / top_p 0,95 / top_k 20, máximo 4 llamadas a herramientas por caso, un intento.

| Modelo | Ejecuta | Imprimible (e2e) | Geometría (e2e, casos puntuados) |
|---|---:|---:|---:|
| Qwen3.5-4B base | 2,7% (4/150) | 2,7% (4/150) | 0,0% (0/146) |
| Este modelo | 53,3% (80/150) | 48,3% (72/149) | 10,1% (9/89) |
| Profesor (DeepSeek V4.1 Flash) | 88,0% (132/150) | 85,1% (126/148) | 37,5% (18/48) |

La mejora en ejecución es de 50,7 puntos sobre la base (79 victorias, 3 derrotas; McNemar exacto p = 3,8e-20; IC 95% bootstrap pareado [+42,0, +59,3] puntos). El perfil de fallo cambia: la base inventa llamadas a la API en 85 casos, mientras que el modelo ajustado acierta la API y falla más tarde, normalmente por sólido inválido (32 casos). El autor advierte que las tasas de geometría descansan en evidencia escasa: solo 19 de los 71 casos con cotas llevan comprobaciones dimensionales para este modelo, y ningún caso informal las lleva. Existe además un modelo de etapa 2 (muestreo por rechazo on-policy, 430 filas) evaluado al 44,0% de ejecución, pero corrió en hardware alquilado con otro setup de servicio, por lo que la diferencia con el 53,3% no es atribuible solo al modelo.

## Requisitos de hardware

- VRAM estimada: unos 5 GB para Q8_0 (4,48 GB de pesos más overhead de contexto) y unos 3,5 GB para Q4_K_M (2,74 GB de pesos).
- GPU recomendadas: cualquier GPU con 8 GB o más. Una RTX 3060 de 12 GB o una RTX 4060 Ti de 16 GB sirven para Q8_0 con contexto amplio; A100 y H100 son sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes, con `-ngl 99` para descargar todas las capas.
- Despliegue: llama.cpp mediante `llama-server` es la vía documentada por el autor, con `--jinja` para el chat template y `--parallel 2`. No se documentan recetas para vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. La receta de evaluación fija `max_tokens` en 65.536 y un máximo de 4 llamadas a herramientas por caso, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tasa de ejecución (banco 150) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PartCraft v2 (este modelo) | 4,2B | 24.576 (entrenamiento) | 53,3% | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-4B base | ~4B | no disponible | 2,7% | Apache-2.0 | Hugging Face |
| DeepSeek V4.1 Flash (profesor) | no disponible | no disponible | 88,0% | no disponible | API propietaria |

La comparación con modelos generalistas de código (por ejemplo, variantes de Qwen-Coder o Llama de tamaño similar) no está disponible en la información proporcionada: no se han publicado resultados de esos modelos sobre este banco concreto, y las métricas de ejecución de código no son trasladables entre arneses distintos.

## Limitaciones y advertencias

- Una sola pieza sólida conectada por respuesta. Los ensamblajes multicuerpo están fuera de alcance y el modelo los rechaza.
- Modelo solo texto: este checkpoint no incluye pesos de visión, aunque el base Qwen3.5-4B pudiera tenerlos.
- Requiere el arnés `build`/`edit`. Una chat completion de un solo turno queda fuera de su formato de entrenamiento y obtiene puntuaciones mucho peores.
- Los programas generados deben ejecutarse dentro del ejecutor en subproceso del arnés, que protege contra accidentes pero no contra código adversarial. No es un sandbox de seguridad.
- "Imprimible" significa que lamina bajo un perfil fijado de PrusaSlicer en una cama de 250 x 210 x 210 mm, no que la pieza se haya fabricado físicamente.
- Riesgo de alucinación de API reducido pero no eliminado: la base fallaba inventando llamadas; el modelo ajustado acierta la API y falla en la validez del sólido (32 casos de 150).
- Evidencia limitada en geometría: solo 9 de 89 casos puntuados superan la comprobación geométrica, y la cobertura de cotas dimensionales es parcial (19 de 71 casos con cotas).
- Idioma: solo inglés declarado. No se documenta rendimiento en castellano ni en otros idiomas.
- Sesgos: no se documenta ninguna evaluación de sesgos en la información disponible.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el modelo base también debe cumplir su propia licencia Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hasnate/qwen3.5-4b-partcraft-cad
- Repositorio del proyecto PartCraft: https://github.com/HasNate618/partcraft
- Dataset PartCraft v2: https://huggingface.co/datasets/hasnate/partcraft-cad
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Documentación de CadQuery: https://cadquery.readthedocs.io/
