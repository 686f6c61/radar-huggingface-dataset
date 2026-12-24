# ling0907/hello-2b

## Resumen

Hello-2B es un repositorio satírico publicado por el usuario ling0907 en Hugging Face que se presenta como un modelo de lenguaje conversacional, pero que en realidad implementa un script de PowerShell de 194 bytes sin pesos neuronales. Ante cualquier entrada del usuario devuelve siempre la misma cadena de dos caracteres chinos ("你好"). El propio autor lo describe como "un modelo sin parámetros" y admite explícitamente que no es una red neuronal ni un modelo de lenguaje de propósito general.

La relevancia del proyecto es exclusivamente humorística y educativa: sirve como caricatura de los benchmarks y de las comparativas infladas de modelos, y como recordatorio de que las etiquetas y metadatos de Hugging Face (pipeline text-generation, idiomas zh y en, licencia MIT) pueden aplicarse a artefactos que no son modelos de aprendizaje automático.

Conviene advertir al lector de que, pese al nombre "2B" y a las etiquetas que sugieren un modelo de 2.000 millones de parámetros, las cifras citadas por el autor (0 parámetros, 0 bytes de pesos) y la naturaleza del artefacto no corresponden a ningún modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplicable: script de PowerShell de 194 bytes, sin red neuronal ni pesos |
| Parametros totales | 0 (según el autor) |
| Parametros activos | No aplicable |
| Longitud de contexto | No disponible (no hay ventana de contexto; entrada ignorada) |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | Etiquetados como zh y en; la única salida real es la cadena china "你好" |
| Licencia | MIT |
| Formato de pesos | No disponible (0 bytes de pesos; el artefacto es un archivo .ps1) |

## Arquitectura y entrenamiento

No existe arquitectura de aprendizaje automático. El artefacto es un script `hello2b.ps1` que lee la entrada del usuario en un bucle de consola y, para cualquier prompt, imprime la cadena fija `你好` hasta que el usuario escribe `/exit`. No hay tokenización, ni decodificación autorregresiva, ni pasos de generación más allá de una única operación de salida fija, según la propia model card.

Tampoco hubo entrenamiento: el autor indica que no hay pesos, ni dataset, ni proceso de RLHF o DPO. Los metadatos del repositorio (pipeline `text-generation`, librería `other`, etiquetas de PowerShell, Windows, automatización y scripts de consola) describen correctamente el artefacto como una demostración de consola, no como un modelo.

## Capacidades

- Aceptar texto introducido por el usuario en una consola de PowerShell.
- Devolver siempre la misma salida de dos caracteres chinos ("你好"), con consistencia del 100 % según el autor.
- Ejecutarse localmente sin conexión a Internet una vez disponible el script.
- Funcionar sin descarga de pesos, sin entorno Python, sin CUDA y sin GPU.
- Terminar la sesión al introducir `/exit`.
- No realiza razonamiento, recuperación de conocimiento, generación de código, matemáticas, visión ni tool calling.
- No soporta agentes, razonamiento multi-paso ni capacidades multilingües efectivas.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Prueba de humo de entornos Windows con PowerShell: verificar que la consola y la política de ejecución de scripts funcionan antes de desplegar herramientas reales; el coste de arranque (~1 s) aísla el comportamiento del host.
- Material docente sobre escepticismo ante metadatos: ilustrar cómo una ficha de Hugging Face puede etiquetarse como `text-generation` y `zh, en` sin contener un modelo real, útil en talleres sobre evaluación crítica de repositorios.
- Ejemplo reproducible de medición de latencia de arranque de PowerShell vs. bucle en caliente: el autor reporta ~968-1.062 ms de arranque en frío y ~0,85 ms por turno en régimen estable, lo que sirve para calibrar herramientas de profiling de consola.
- Stub de un bot de consola en pruebas de integración de interfaces: sustituir un chatbot real por una respuesta determinista y verificable (`你好`) para comprobar el bucle de lectura/escritura de la interfaz sin dependencias externas.
- Demostración de scripts de consola con consumo de memoria mínimo: el autor mide ~76 MB de working set / ~57 MB privados, útil para comparar el coste base de un proceso PowerShell frente a un runtime de inferencia.
- Ejercicio de documentación y publicación en Hugging Face: el repositorio incluye ficha bilingüe (inglés y chino), portada e insignias, y sirve como plantilla de estructura de model card para talleres de publicación.

## Benchmarks y rendimiento

El autor no publica benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K u otros). Sus únicas mediciones son de latencia, throughput y memoria en su máquina Windows (PowerShell 5.1, script de 194 bytes):

| Metrica | Hello-2B (medido por el autor) | Nota |
|---|---|---|
| Arranque en frio, primer turno (10 ejecuciones) | min 968 ms, mediana 1.062 ms | Dominado por el arranque de `powershell.exe`; una sesión vacía cuesta ~1.041 ms |
| Latencia por turno en regimen estable | ~0,85 ms/turno | Una sesión caliente, 500 turnos, sin contar arranque |
| Throughput en regimen estable | ~1.177 turnos/s (~2.354 caracteres/s de salida) | Caracteres de salida, no tokens; no hay tokenización |
| Tiempo de carga del modelo | 0 s | No hay pesos |
| Longitud de salida | Exactamente 2 caracteres chinos | Determinista por diseño |
| Memoria en ejecución | ~76 MB working set / ~57 MB privados | Casi todo es el proceso host de PowerShell |
| Tokens por segundo | No aplicable | No tokeniza ni genera tokens |

El autor advierte explícitamente de que no publica cifras fabricadas de tokens por segundo y que las suyas deben remedirse en el hardware del usuario. Cualquier cifra de calidad de tarea sería inexistente: el modelo no comprende los prompts.

## Requisitos de hardware

- VRAM: no requiere GPU (0 bytes de pesos según el autor).
- GPU recomendadas: ninguna; el artefacto se ejecuta en CPU como script de PowerShell.
- Cabe en cualquier equipo (consumer o no) con Windows y PowerShell; no depende de GPU ni de CUDA.
- Opciones de despliegue: ejecución directa del archivo `hello2b.ps1` en PowerShell. No es aplicable vLLM, llama.cpp, Ollama ni TGI porque no hay modelo ni pesos.
- Latencia: ~968-1.062 ms de arranque en frío en el equipo del autor (PowerShell 5.1) y ~0,85 ms/turno en caliente.
- Throughput: ~1.177 turnos/s en régimen estable y ~2.354 caracteres/s de salida (medido por el autor, no en tokens).
- Memoria: ~76 MB de working set / ~57 MB privados, prácticamente todo el proceso host.

## Comparativa con modelos similares

El autor propone una comparativa de despliegue frente a modelos abiertos reales (Qwen2.5-7B-Instruct, Mistral-7B-Instruct-v0.3, Llama-3.1-8B-Instruct y DeepSeek-R1-Distill-Qwen-32B), y advierte de que es una comparación de simplicidad de despliegue y comportamiento predecible, no de calidad de tarea. No existen modelos comparables en la misma categoría (script fijo de consola) que se conozcan a partir de la información disponible.

| Modelo | Entorno de despliegue | Descarga de pesos | Hardware | Complejidad de setup | Comportamiento de salida |
|---|---|---|---|---|---|
| Hello-2B | PowerShell | 0 bytes | Sin GPU | Un archivo .ps1 | Siempre `你好` |
| Qwen2.5-7B-Instruct | Runtime + archivos del modelo | Varios GB | Revisar RAM/VRAM | Setup de runtime y modelo | Texto de longitud variable |
| Mistral-7B-Instruct-v0.3 | Runtime + archivos del modelo | Varios GB | Revisar RAM/VRAM | Setup de runtime y modelo | Texto de longitud variable |
| Llama-3.1-8B-Instruct | Runtime + archivos del modelo | Varios GB | Revisar RAM/VRAM | Setup de runtime y modelo | Texto de longitud variable |
| DeepSeek-R1-Distill-Qwen-32B | Runtime + archivos del modelo | Mucho mayores | Más exigente | Runtime, modelo y hardware | Razonamiento de longitud variable |

Nota del autor: los tamaños y requisitos varían según precisión, cuantización, formato y runtime; la tabla es una comparación de alto nivel, no ejecutada sobre hardware idéntico.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no comprende prompts, no razona, no recupera conocimiento, no escribe código ni genera respuestas variadas; es una demostración de respuesta fija.
- El nombre "2B" y la etiqueta `text-generation` son engañosos: no existen 2.000 millones de parámetros ni pesos descargables.
- No tiene ventana de contexto efectiva: la entrada se ignora sistemáticamente.
- La salida es determinista y monosilábica en caracteres chinos, por lo que cualquier uso productivo real falta a su propósito.
- La licencia MIT permite uso comercial del script sin restricciones, pero eso no lo convierte en un componente válido para tareas de IA.
- Consumo de memoria y latencia dependen del host de PowerShell (arranque de ~1 s); las cifras de rendimiento citadas se midieron en el equipo del autor con PowerShell 5.1.
- La model card incluye secciones abiertamente ficticias (por ejemplo, un "Hall of Fame" inventado) y el propio autor reconoce que es un repositorio broma: no debe citarse como benchmark ni como evidencia de capacidades.
- Riesgo de confusión en catálogos y pipelines de descubrimiento que filtren por pipeline o etiquetas de idioma: conviene excluirlo de listas de modelos evaluables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ling0907/hello-2b
- Ficha en chino mencionada en la model card: `readme-zh.md` dentro del repositorio
- Imagen de portada mencionada: `assets/cover.png` dentro del repositorio
- Script de ejecución mencionado: `hello2b.ps1` dentro del repositorio
- Autor: ling0907 (https://huggingface.co/ling0907)
- No se han encontrado papers, blogs, demos ni otros enlaces en la información disponible.
