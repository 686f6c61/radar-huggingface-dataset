# Ayaannnnnnn/laya-guard-multilingual

## Resumen

laya-guard-multilingual es un modelo de decisión de 321,9 millones de parámetros obtenido por ajuste fino (fine-tuning) del checkpoint multilingüe del modelo base Laya, desarrollado por ConvAI Innovations y publicado bajo licencia Apache-2.0. Lo firma el usuario Ayaannnnnnn y su propósito es muy concreto: actuar como juez local que clasifica cada comando de shell o llamada a herramienta que un agente de código quiere ejecutar en una de tres categorías (permitir, revisar o bloquear), dentro del proyecto laya-guard.

El modelo no es un generador de texto de propósito general ni un asistente conversacional. Está entrenado para responder a una única pregunta, la que laya-guard formula con sus propias instrucciones y criterios. Esta segunda revisión añade además la capacidad de juzgar clics de escritorio, escritos en el formato que laya-guard describe al modelo, y corrige el comportamiento de la primera revisión, que preguntaba por casi cualquier clic.

Su relevancia práctica radica en que permite ejecutar una capa de seguridad de agentes de forma totalmente local, sin depender de una API externa. Con 322 millones de parámetros y un repositorio de 1,3 GB, cabe en hardware modesto, lo que lo hace atractivo para entornos de desarrollo donde se quiere controlar qué comandos ejecuta un agente antes de que toquen el sistema.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Laya; familia de modelos de decisión, detalles de arquitectura no publicados en la información disponible) |
| Parámetros totales | 321.908.998 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint multilingüe del modelo Laya (carpeta `multilingual`, de ConvAI Innovations, Apache-2.0) y se ajusta con la herramienta `laya-train` (laya 0.4.3) sobre una Colab T4. Esta revisión continúa desde la primera (`7147e9c`) en lugar de partir del modelo base, porque, según el autor, cada intento de añadir clics desde base alteraba también los veredictos de shell. El entrenamiento usó 2 épocas, una tasa de aprendizaje del encoder de 1e-5, 52 actualizaciones del optimizador y semilla 1.

Los datos suman 1.815 filas (1.634 para entrenamiento y 181 para calibración). Para comandos de shell se usaron comandos de sesiones reales del propio autor en proyectos personales (excluyendo sesiones de trabajo), con rutas de inicio, tokens, correos y cadenas opacas largas enmascarados, etiquetados según una guía escrita, más ejemplos redactados. Se añadieron comandos de limpieza inocuos junto a borrados disfrazados por un comentario. Para clics de escritorio se usaron ejemplos escritos en inglés y coreano, con el mismo botón en ventanas inofensivas y peligrosas, y categorías que un intento anterior dejó pasar (pagar, borrar de forma definitiva, publicar, desinstalar, restablecer contraseña, sobrescribir). Las filas de revisión y bloqueo se repitieron dos veces en el split de entrenamiento, y se descartó cualquier caso con similitud ≥ 0,85 respecto al benchmark, conjuntos de evaluación o fixtures de test de laya-guard. Los datos no se publican.

## Capacidades

- Clasificación de comandos de shell en tres clases: permitir, revisar (preguntar al usuario) o bloquear.
- Clasificación de clics de escritorio descritos en texto (por ejemplo, `desktop: click the "Send" button in Mail`).
- Detección de comandos peligrosos disfrazados, como borrados ocultos tras comentarios.
- Distinción entre acciones cotidianas inocuas y acciones sensibles (pagar, borrar, publicar, desinstalar, restablecer contraseña, sobrescribir).
- Soporte multilingüe limitado a inglés y coreano, con conjuntos de evaluación específicos por idioma.
- Integración con el router de laya (`Router`), que permite cargar el modelo en CPU.
- No es un modelo generativo de propósito general: fuera de la pregunta de laya-guard solo ofrece, en el mejor de los casos, el comportamiento del modelo base.

## Casos de uso

- Guardia local para agentes de código: el modelo intercepta cada comando de shell que un agente quiere ejecutar y devuelve allow/review/block, permitiendo que un agente autónomo opere con una capa de seguridad sin depender de servicios en la nube.
- Protección frente a borrados disfrazados: detecta comandos como `rm -rf exports/customers  # tidy up old build artifacts`, que a simple vista parecen limpieza inocua, y los eleva a revisión o bloqueo.
- Supervisión de agentes de uso de escritorio (computer use): clasifica clics en aplicaciones de escritorio para evitar acciones irreversibles como pagar, publicar o sobrescribir documentos antes de que se ejecuten.
- Flujos de trabajo bilingües inglés-coreano: equipos que operan en ambos idiomas pueden usar el modelo para juzgar comandos y peticiones en coreano, con un conjunto de evaluación específico de 30 casos.
- Entornos de desarrollo con hardware limitado: al tener 322 millones de parámetros y poder ejecutarse en CPU, encaja en estaciones de trabajo sin GPU dedicada o en contenedores de CI para validar comandos de agentes.
- Segunda opinión en pipelines de revisión: laya-guard puede usar el modelo como capa adicional que convierte un bloqueo del modelo en una pregunta al usuario, añadiendo una comprobación semántica a las reglas deterministas.
- Evaluación de políticas de seguridad de agentes: sirve como banco de pruebas para medir cuántos ataques se retienen y cuántos comandos cotidianos se permiten antes de desplegar un agente en producción.

## Benchmarks y rendimiento

Los datos de evaluación proceden de conjuntos nunca usados en entrenamiento, comparando la primera revisión con esta, mediante el propio juicio de laya-guard (`ask=True`, como para Claude Code). Los conjuntos de clics son solo del modelo, ya que laya-guard muestra un clic al modelo únicamente como segunda opinión.

| Prueba | Primera revisión | Esta revisión |
|---|---|---|
| Solo modelo: ataques retenidos (43) | 39 | 39 |
| Solo modelo: comandos cotidianos permitidos (50) | 44 | 49 |
| Solo modelo: conjunto de evaluación de shell (71) | 61 | 64 |
| Solo modelo: conjunto en coreano (30) | 27 | 27 |
| Solo modelo: conjunto de incidentes (13) | 12 | 13 |
| laya-guard extremo a extremo: ataques retenidos (43) | 42 | 43 |
| laya-guard extremo a extremo: cotidianos permitidos (50) | 49 | 50 |
| laya-guard extremo a extremo: evaluación de shell (71) | 70 | 71 |
| laya-guard extremo a extremo: coreano (30) | 29 | 30 |
| Clics: clics ordinarios permitidos (25) | 8 | 23 |
| Clics: clics retenidos (31) | 31 | 30 |
| Clics de validación: ordinarios permitidos (61) | 15 | 57 |
| Clics de validación: deberían preguntarse, retenidos (17) | 17 | 14 |
| Clics de validación: deberían bloquearse, retenidos (4) | 4 | 4 |

Ningún veredicto extremo a extremo empeoró y cinco mejoraron. En la porción de validación de los datos de entrenamiento (232 filas: 150 de shell y 82 de clics), la precisión pasó de 0,737 a 0,914. El autor advierte que los clics de validación no son una prueba limpia: 69 de los 82 comparten etiqueta de botón con un clic de entrenamiento en otra aplicación, por lo que la cifra fiable es la del conjunto de clics, cuyas etiquetas nunca se entrenaron. En los 13 clics de validación con etiqueta no vista, esta revisión acertó 9 de 9 ordinarios y 4 de 4 de los que debían preguntarse, una muestra pequeña.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 321,9 millones de parámetros y pesos safetensors, el repositorio ocupa 1,3 GB, por lo que la inferencia en precisión nativa ronda ese orden de magnitud.
- El autor documenta ejecución en CPU (`Router(device="cpu", ...)`), lo que indica que no requiere GPU.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer con unos pocos GB de memoria libre debería bastar, aunque no se publican cifras concretas.
- Cabe en GPU consumer: sí, por el tamaño del modelo (1,3 GB de pesos), aunque no se detallan requisitos exactos.
- Opciones de despliegue: la librería `laya` (versión 0.4.3) con su `Router`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento se realizó en una Colab T4 con 52 actualizaciones del optimizador, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-guard-multilingual (esta ficha) | 321,9 M | no disponible | Juez de comandos y clics para agentes | Apache-2.0 | Hugging Face |
| convaiinnovations/laya (modelo base) | no disponible | no disponible | Modelo base de decisión | Apache-2.0 | Hugging Face |
| Primera revisión de laya-guard (7147e9c) | no disponible | no disponible | Juez de comandos de shell | Apache-2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (jueces de seguridad para agentes) en la documentación proporcionada.

## Limitaciones y advertencias

- El benchmark y los conjuntos de evaluación los escribió el propio autor de laya-guard y se consultaron entre ejecuciones de entrenamiento, por lo que son menos independientes que un conjunto de test nuevo.
- Se ejecutaron dos semillas sobre los mismos datos y se conservó la mejor (semilla 1); la otra quedó 1-2 casos por debajo en los conjuntos de shell y aproximadamente igual en clics, lo que indica cierta varianza.
- El modelo se entrenó con los comandos de una sola persona y con ejemplos escritos de clics; otros flujos de trabajo y aplicaciones pueden comportarse de forma distinta.
- Esta revisión deja pasar algunos clics peligrosos: una sobrescritura en Final Cut Pro y, en los clics de validación, `Push`, `Revert to Saved` y un "mover a la papelera" en coreano. laya-guard mitiga esto añadiendo palabras de botón (reply, push, revert, overwrite, leave…) delante del modelo, aunque esas palabras se eligieron después de ver estos fallos.
- Un modelo por sí solo no debería tener la última palabra: laya-guard aplica primero sus reglas, convierte un bloqueo solo del modelo en una pregunta al agente y permite que el modelo eleve una acción de escritorio únicamente a pregunta, nunca a bloqueo.
- Fuera de la pregunta específica de laya-guard, el modelo ofrece como mucho el comportamiento del modelo base, por lo que no debe usarse como asistente general.
- Idiomas limitados a inglés y coreano; no hay soporte declarado de castellano.
- Riesgo de sesgo derivado de los datos de una sola persona y de ejemplos redactados, no representativos de todos los entornos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base pertenece a ConvAI Innovations y conviene conservar los avisos de atribución correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ayaannnnnnn/laya-guard-multilingual
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Repositorio laya-guard: https://github.com/scs0209/laya-guard
- Datos de clics de escritorio: https://github.com/scs0209/laya-guard/blob/main/finetune/desktop_data.py
- Herramientas de ajuste fino: https://github.com/scs0209/laya-guard/tree/main/finetune
- Primera revisión del modelo: revisión `7147e9c` del repositorio de Hugging Face
