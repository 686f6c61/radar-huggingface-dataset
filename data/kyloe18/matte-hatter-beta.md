# Kyloe18/matte-hatter-beta

## Resumen

Matte Hatter es una aplicación de rotoscopia asistida por IA para el entorno de composición visual Nuke, distribuida como instalador para Macs con Apple Silicon (arquitectura arm64). El desarrollo corre a cargo de Gavin Whittaker y el producto se encuentra en fase de beta pública, con versión 0.4.11. Su propósito es generar mattes (máscaras de recorte) de personas y objetos directamente dentro del nodo de composición de Nuke, un flujo de trabajo habitual en estudios de VFX (efectos visuales) que tradicionalmente exige horas de trabajo manual de rotoscoping.

El repositorio de Hugging Face actúa exclusivamente como servidor de descarga del instalador, no como un repositorio de pesos de modelo abiertos. El artefacto principal es un archivo DMG de 4,4 GB firmado y notarizado por Apple, con un hash SHA-256 público para verificación de integridad. No se publican pesos, arquitectura de red, parámetros, longitud de contexto ni datos de entrenamiento; los únicos metadatos técnicos disponibles son la plataforma objetivo (macOS Apple Silicon), los tags de dominio (Nuke, VFX, matting, rotoscoping) y el tamaño total del repo (13,3 GB).

La relevancia de Matte Hatter radica en su integración nativa en Nuke y en la optimización para Apple Silicon, lo que permite a artistas de composición ejecutar matting con IA en máquinas de escritorio sin depender de infraestructura cloud. El modelo propietario interno no es auditable ni reemplazable, y el uso comercial en beta está sujeto a acuerdo con el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `matte-hatter-beta-terms` (otros; condiciones en https://github.com/gavdalf/matte-hatter-beta/blob/main/LICENSE.md) |
| Formato de pesos | No disponible (distribucion como instalador DMG, no como pesos) |

Datos adicionales del paquete:

| Campo | Valor |
|---|---|
| Plataforma | macOS Apple Silicon (arm64) |
| Entorno de uso | Nuke (composicion VFX) |
| Version beta | 0.4.11-beta |
| Tarea principal | Matting de personas y objetos / rotoscoping |
| Tamano del instalador | 4,4 GB |
| Tamano total del repositorio HF | 13,3 GB |
| SHA-256 (DMG) | `cec5d8ac84f46f94a1599374f37dd200dd085a4862d8654881e47f3a3f6ad776` |
| Firma | Firmado y notarizado por Apple |
| Descargas / Likes en HF | 0 / 0 |
| Fecha de creacion | 2026-12-03 |
| Ultima actualizacion | 2026-12-25 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo subyacente (transformer, U-Net, red de segmentacion o cualquier otra variante), el numero de parametros, el conjunto de datos de entrenamiento, el numero de tokens o imagenes procesadas, ni si se ha empleado tecnicas como fine-tuning supervisado, reinforcement learning o aprendizaje auto-supervisado. La model card no incluye detalles tecnicos de investigacion, paper asociado ni datos de ablacion.

La unica informacion disponible es la de empaquetado y despliegue: el componente se distribuye como una aplicacion de escritorio instalada mediante DMG firmada y notarizada, disenada especificamente para Macs con chips Apple Silicon (M1/M2/M3/M4). El hecho de que los tags incluyan "macos" y la distribucion sea solo binaria sugiere un modelo empaquetado con frameworks optimizados para Apple Silicon (posiblemente Core ML o Metal), pero esto no se confirma en la documentacion publicada.

## Capacidades

- Generacion de mattes de personas y objetos directamente dentro de Nuke.
- Asistencia a tareas de rotoscoping para composicion VFX.
- Ejecucion local en Macs Apple Silicon, sin requerir envio de imagenes a la nube.
- Integracion nativa en el pipeline de Nuke (node-based compositing).
- Instalacion con verificacion de integridad mediante SHA-256 y notarizacion de Apple.
- No se documentan capacidades de generacion de texto, vision generalista, codigo, tool calling ni agentes.

## Casos de uso

- Rotoscopia de personajes en planos de accion: el artista carga una secuencia en Nuke y Matte Hatter genera mattes iniciales que se refinan manualmente, reduciendo el tiempo de trabajo por plano respecto al rotoscoping manual.
- Extraccion de mattes de utileria y props: en composiciones donde se requiere aislar objetos como armas, vehiculos o disfraces, el modelo produce una mascara base que puede combinarse con roto manual para bordes finos.
- Limpieza de fondos en postproduccion publicitaria: para separar producto y figura en tomas de plato, la generacion de mattes permite aplicar colorimetria, reencuadres o cambios de fondo de manera no destructiva.
- Prototipado de VFX en etapas tempranas: equipos de supervision pueden obtener previsiones rapidas de recortes antes de comprometer horas de roto en produccion, todo ello en un Mac local.
- Pipelines de television y cine con Apple Silicon: estudios que ya trabajan con estaciones Mac Studio o MacBook Pro pueden incorporar la herramienta sin cambios de infraestructura.
- Formacion y pruebas academicas: uso libre en contexto personal y de test permite a estudiantes de composicion experimentar con flujos de rotoscopia asistida por IA en Nuke.
- Automatizacion de tareas de cleaning con mattes provisionales: mattes gruesos generados rapidamente pueden alimentar nodos de paint o clone en Nuke para retoques iniciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta metricas de calidad de matte (IoU, F1, error de borde), tiempos de inferencia por frame ni comparaciones con alternativas.

## Requisitos de hardware

- Plataforma obligatoria: macOS sobre Apple Silicon (arm64). No se soportan Macs Intel ni Windows/Linux segun la informacion publicada.
- Almacenamiento: al menos 4,4 GB para el instalador DMG; es previsible que el uso requiera espacio adicional para cache y ficheros temporales, no especificado.
- VRAM/unified memory: no disponible. Al depender de Apple Silicon, el modelo emplea memoria unificada del chip; no se publican requisitos minimos de RAM. Dado el tamano del instalador (4,4 GB), una configuracion con 16 GB o mas de memoria unificada es razonable, pero no esta confirmado por el autor.
- GPU recomendadas: no disponibles; implicitamente, chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No hay soporte documentado para NVIDIA A100, H100 ni RTX 4090.
- Opciones de despliegue: unicamente instalacion del DMG en macOS. No hay artefactos GGUF, safetensors, ONNX, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / herramienta | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Matte Hatter 0.4.11-beta | App Nuke + IA de matting | No disponible | No disponible | No disponible | Beta, comercial por acuerdo | DMG macOS Apple Silicon |
| Herramientas de rotoscopia asistida por IA en Nuke (p. ej. plugins comerciales de terceros) | Plugin comercial | No disponible | No disponible | No disponible | Propietaria | Comercial |
| Modelos abiertos de segmentacion de video | Redes de segmentacion | No disponible | No disponible | No disponible | Variable | Pesos abiertos |

Nota: no se dispone de datos suficientes en la informacion proporcionada para realizar una comparativa cuantitativa fiable con alternativas concretas. La comparativa se limita a categorias generales.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos del modelo; solo el instalador DMG. No es posible inspeccionar, auditar, reentrenar ni modificar el modelo subyante.
- Uso comercial restringido: la beta es gratuita solo para uso personal y pruebas; el uso comercial requiere acuerdo con el autor segun los terminos.
- Dependencia de plataforma: solo macOS Apple Silicon. Esto limita su uso en estudios con estaciones Intel, Windows o Linux.
- Riesgo de calidad de matte no cuantificado: al no publicarse benchmarks, la precision en bordes finos (pelo, ropa, movimiento rapido) no puede evaluarse a priori.
- La condicion de "beta publica" implica posibles cambios de API, flujo de trabajo o condiciones de licencia sin aviso.
- No hay garantia de soporte ni SLA documentado.
- Riesgo de sesgo o limitaciones por tipo de material de entrada (iluminacion, oclusiones, tipos de objetos) no documentado.
- El codigo de la aplicacion no es abierto: los datos de entrenamiento y la procedencia del modelo interno no son verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Kyloe18/matte-hatter-beta
- Repositorio GitHub e instrucciones de instalacion: https://github.com/gavdalf/matte-hatter-beta
- Notas de version: https://github.com/gavdalf/matte-hatter-beta/blob/main/RELEASE-NOTES.md
- Licencia y terminos: https://github.com/gavdalf/matte-hatter-beta/blob/main/LICENSE.md
