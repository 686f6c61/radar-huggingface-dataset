# jlabs1729/SARA-Desktop

## Resumen

SARA-Desktop es el repositorio de distribución de la aplicación de escritorio SARA, un espacio de trabajo de IA privado que se ejecuta íntegramente en el ordenador del usuario. No es un modelo de pesos en sí: el repositorio contiene instaladores para macOS (Apple Silicon, versión 1.5.6) y Windows x64/ARM64 (versión 1.5.7, en acceso anticipado), y agrupa un runtime de Ollama integrado que ejecuta localmente el modelo SARA MathCore 8B, alojado en un repositorio distinto del mismo autor (jlabs1729).

El problema que aborda es la privacidad: ninguna conversación ni archivo del usuario pasa por un modelo en la nube. La aplicación ofrece chat con verificación de afirmaciones contra fuentes, base de conocimiento local con pseudonimización de datos personales, revisión y reparación de código (DevSpace), un agente que opera aplicaciones y mensajería con confirmación previa (CoworkSpace), generación de documentos (PaperSpace) y una capa antiransomware con bóveda de recuperación (NullGuard). En la primera ejecución descarga una única vez unos 5 GB del modelo GGUF y después funciona sin conexión.

Su relevancia actual radica en el modelo de entrega: un paquete de 1,7 GB en el repositorio que incluye instaladores sin firmar, con hashes SHA-256 publicados, requisitos moderados (16 GB de RAM recomendados, 8 GB mínimos, unos 10 GB de disco) y una licencia EULA propia, lo que lo sitúa en la categoría de asistentes locales de escritorio más que en la de modelos entrenados desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (aplicación de escritorio que ejecuta SARA MathCore 8B mediante Ollama; arquitectura del modelo no especificada) |
| Parametros totales | 8B (del modelo SARA MathCore 8B referenciado; el paquete incluye instaladores, no pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (formato del modelo descargado en la primera ejecución; cuantización concreta no disponible) |
| Idiomas soportados | no disponible (interfaz y documentación en inglés) |
| Licencia | sara-desktop-eula (licencia propia; enlace: https://sara-ai.site/terms) |
| Formato de pesos | no aplica al repositorio (contiene .dmg, .exe y .msi); el modelo se distribuye como GGUF en el repositorio SARA-MathCore-8B-GGUF |

## Arquitectura y entrenamiento

El repositorio SARA-Desktop no contiene un modelo entrenado, sino artefactos de distribución: instaladores de escritorio con un runtime de Ollama embebido que carga el modelo local SARA MathCore 8B en formato GGUF. No se dispone de información sobre arquitectura interna del modelo, número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

Las innovaciones descritas en la model card son de sistema, no de entrenamiento: verificación de afirmaciones oración a oración contra las fuentes mediante un kernel lógico determinista que clasifica cada oración como implicada, contradicha o indecidida (con reescritura obligatoria a partir de las fuentes cuando hay contradicción); división de respuestas de tres o más partes en escritura secuencial para preguntas que lo exigen y modo directo para hechos simples; y una capa de comprobación de hechos que solo marca una afirmación cuando la oración fuente la enuncia explícitamente. El autor indica que, en una prueba de 40 oraciones contra artículos reales de Wikipedia, ninguna oración verdadera se marcó como falsa.

## Capacidades

- Chat local con verificación de afirmaciones contra fuentes y pie que indica el respaldo de cada afirmación.
- Base de conocimiento privada: indexación local de archivos con pseudonimización previa de información personal.
- DevSpace: revisión y reparación de código función por función.
- CoworkSpace: agente que opera aplicaciones y mensajeros, con confirmación del usuario antes de cada acción.
- PaperSpace: generación de informes y documentos exportables a archivo.
- NullGuard: congelación de cambios masivos de archivos con patrón de ransomware y bóveda de recuperación.
- Búsqueda web con control de fuentes y detección de citas inexistentes (1.5.5 y 1.5.6).
- Respuestas de detalle variable: el modelo decide la extensión; "en más detalle" amplía y los hechos simples se mantienen breves.
- Control remoto desde sara-ai.site/chat con "Answer from my computer" hacia el runtime completo en Mac (1.5.4 en macOS, 1.5.5 en Windows).
- Soporte de emparejamiento por LAN con el móvil (no disponible aún en Windows ARM64).
- Tool calling, function calling y modo de razonamiento explícito: no documentados en la información disponible.

## Casos de uso

- Asistente personal sin conexión: tras la descarga inicial de 5 GB, el usuario conversa con un modelo local sin que las conversaciones salgan del equipo, lo que encaja en entornos con requisitos de privacidad estrictos o sin internet fiable.
- Análisis documental interno: la base de conocimiento local indexa archivos propios y pseudonimiza datos personales antes de procesarlos, adecuada para consultar contratos, notas o documentación interna sin subirlos a terceros.
- Revisión de código en escritorio: DevSpace permite revisar y reparar funciones una a una antes de integrarlas en el repositorio, útil para desarrolladores que no quieren exponer código propietario a APIs externas.
- Automatización asistida con supervisión: CoworkSpace automatiza tareas entre aplicaciones y mensajería pero pide confirmación en cada paso, un patrón apto para flujos internos donde la autonomía total es inaceptable.
- Redacción de informes y documentos: PaperSpace genera documentos exportables a archivo, con la ventaja de que el contenido y las fuentes quedan en la máquina.
- Protección contra ransomware: NullGuard congela cambios masivos de archivos y mantiene una bóveda de recuperación, relevante en puestos de trabajo expuestos a adjuntos sospechosos.
- Verificación de afirmaciones sobre fuentes web: el kernel lógico descarta o reescribe oraciones no entailed y marca las no decididas, útil para resúmenes de investigación donde importa distinguir lo respaldado de lo incierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor solo aporta una referencia cualitativa de latencia: en un Mac Apple Silicon de 16 GB, una pregunta ordinaria tardó aproximadamente un minuto y una detallada varios minutos; la verificación lógica añade unos 12 segundos por oración (máximo 8 oraciones).

## Requisitos de hardware

- RAM: 16 GB recomendados, 8 GB mínimos; unos 10 GB de disco libre.
- Descarga inicial: aproximadamente 5 GB del modelo GGUF en la primera ejecución; después, funcionamiento offline.
- Plataformas soportadas: macOS Apple Silicon (1.5.6), Windows x64 y ARM64 (1.5.7, acceso anticipado).
- GPU dedicada: no se especifica; no se documenta aceleración por CUDA ni requisitos de VRAM.
- Rendimiento medido por el autor: en un Mac Apple Silicon de 16 GB, una pregunta ordinaria tarda alrededor de un minuto y una detallada varios minutos.
- Despliegue: aplicación de escritorio autocontenida con runtime de Ollama integrado; no se documentan opciones alternativas como vLLM, llama.cpp, Ollama independiente o TGI.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos cuantitativos de rendimiento frente a alternativas. La categoría análoga sería la de asistentes de escritorio con modelo local integrado (Ollama o LM Studio como contenedores de un modelo GGUF), pero no se aportan datos que permitan una tabla comparativa rigurosa.

## Limitaciones y advertencias

- Acceso anticipado: las compilaciones de Windows se han probado en máquinas virtuales, no en una gama amplia de equipos.
- Instaladores sin firma de código: Windows SmartScreen bloquea la ejecución por defecto y macOS no está notarizado; el usuario debe seguir los pasos indicados en la model card y verificar el SHA-256 antes de instalar.
- En Windows ARM64 no está disponible el emparejamiento por LAN con el móvil.
- Calidad del modelo subyacente: el propio autor advierte de que, como cualquier modelo de 8B, conviene comprobar los hechos importantes; el riesgo de alucinación no es cero pese a la verificación.
- Latencia alta: entre un minuto y varios minutos por respuesta según detalle, lo que limita su uso interactivo intensivo.
- Licencia propia (sara-desktop-eula, https://sara-ai.site/terms): no es una licencia de código abierto y las condiciones de uso comercial, redistribución y modificación deben consultarse en el enlace; no se detallan en la información disponible.
- Idiomas y sesgos: no se documentan idiomas soportados ni evaluaciones de sesgo.
- Sin trazabilidad de publicación: el repositorio muestra 0 descargas y 0 "me gusta" en el momento de la consulta, por lo que no hay evidencia externa de adopción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jlabs1729/SARA-Desktop
- Modelo GGUF referenciado: https://huggingface.co/jlabs1729/SARA-MathCore-8B-GGUF
- Sitio oficial: https://sara-ai.site
- Condiciones de licencia: https://sara-ai.site/terms
- Chat web: https://sara-ai.site/chat
- Sumas de verificación Windows 1.5.7: https://huggingface.co/jlabs1729/SARA-Desktop/blob/main/1.5.7/SHA256SUMS.txt
- Sumas de verificación macOS 1.5.6: https://huggingface.co/jlabs1729/SARA-Desktop/blob/main/1.5.6/SHA256SUMS.txt
