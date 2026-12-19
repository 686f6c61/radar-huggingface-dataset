# davolu/modcluster-scroll-choreography-v32

## Resumen

ModCluster Scroll Choreography v3.2 (`choreo-gen-v32`) es un modelo de lenguaje pequeño (SLM) especializado, desarrollado por davolu, que genera código de orquestación de scroll para sitios web interactivos ("MotionSites"). Con 24,4 millones de parámetros y un archivo de pesos de 23,5 MB, está entrenado desde cero exclusivamente para producir animaciones ligadas al desplazamiento: movimiento de cámara 3D, scrubbing de vídeo HD, transiciones entre capítulos y fallbacks responsive.

El modelo resuelve un problema muy acotado del desarrollo front-end: convertir una descripción en lenguaje natural de un sitio web en código JavaScript funcional que sincroniza cámara 3D, vídeo y capítulos al hacer scroll. Su relevancia radica en que la inferencia se ejecuta 100 % en el navegador y sin conexión, con 50,2 tokens por segundo en CPU, lo que elimina llamadas a servidor, costes de API y problemas de privacidad.

Se distribuye bajo licencia Apache-2.0 y forma parte del ecosistema ModCluster Website Studio, con SDK open source en GitHub. La información disponible no detalla la arquitectura interna ni el conjunto de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 24,4 M |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (archivo de pesos de 23,52 MB con sha256 `d3181b17c9861d9f0b5fbd166741d2415b8688034afd167aec98ed50b135036f`; incluye `hf_tokenizer.json`) |

## Arquitectura y entrenamiento

La model card indica que el modelo está entrenado desde cero ("trained from scratch") y que su único propósito es la generación de coreografías de scroll interactivas. No se especifica el tipo de arquitectura (transformer, MoE, SSM u otra), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se detallan innovaciones técnicas de inferencia más allá de la ejecución offline en navegador.

El repositorio incluye `training_summary.json` con métricas del entrenamiento y `manifest.json` con metadatos de versión, checksum y resumen de evaluación, pero su contenido no está disponible en la información proporcionada.

## Capacidades

- Generación de código JavaScript para coreografías de scroll en sitios web interactivos.
- Soporte de 8 estilos de coreografía: Cinematic Dive Scrub, Iris Circle Reveal, Horizontal Filmstrip Pin, Parallax Depth Layers, Split Curtain Unveil, Orbital 3D Dolly, Editorial Mask Wipe y Magnetic Snap Chapters.
- Control explícito de variantes: 4 variantes por estilo, lo que da 32 motores de coreografía en total.
- Orquestación de cámara 3D con progreso normalizado de 0.00 a 1.00.
- Scrubbing de vídeo HD sincronizado con el scroll (0 % → 50 % → 100 %).
- Fallbacks: versión apilada para usuarios con preferencia de movimiento reducido, fallback de imagen fija offline y niveles de diseño para móvil.
- Inferencia 100 % offline en navegador, sin llamadas a servidor.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni multilingüismo general.

## Casos de uso

- Generación de landing pages con scroll narrativo: el modelo produce el código de sincronización entre cámara 3D, vídeo y capítulos a partir de una descripción textual del sitio, integrándose en el flujo de ModCluster Website Studio.
- Prototipado rápido de sitios de marca: permite obtener variantes de coreografía (hasta 4 por estilo) sin escribir JS a mano, útil para explorar direcciones visuales en fases tempranas.
- Despliegue en entornos con privacidad estricta: al ejecutarse en el navegador sin conexión, encaja en contextos donde no se permite enviar datos a servidores externos.
- Herramientas de edición web en el cliente: integrable en un editor que previsualice coreografías generadas localmente en portátil o móvil.
- Generación de fallbacks accesibles: el modelo emite automáticamente la versión con movimiento reducido y el fallback de imagen fija, reduciendo trabajo manual de accesibilidad.
- Integración en pipelines de CI/CD de contenido estático: al ser un peso de 23,5 MB con inferencia en CPU, puede ejecutarse en runners ligeros para pregenerar variantes de coreografía durante la build.
- Aplicaciones educativas o demos de animación web: sirve para ilustrar patrones de scroll choreography con ejemplos generados en local.

## Benchmarks y rendimiento

La model card publica una evaluación en vivo sobre 8 prompts abiertos no vistos, encadenando el Model 1 (Design System) con el Model 4 (Scroll Choreography) en Chromium, con salida cruda del modelo y sin post-procesado:

| Metrica | Resultado |
|---|---|
| JS válido y cero errores en tiempo de ejecución | 8 / 8 |
| Coincidencia exacta de estilo de coreografía | 8 / 8 |
| Control explícito de variante (1–4) | 4 / 4 |
| Scrubbing de vídeo HD (0 % → 50 % → 100 %) | 8 / 8 |
| Progreso de cámara 3D (0.00 → 0.50 → 1.00) | 8 / 8 |
| Velocidad de inferencia en CPU | 50,2 tok/s (media de 1.862 tokens) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 24,4 M de parámetros y 23,5 MB de pesos, la huella es mínima y cabe en memoria de cualquier dispositivo.
- GPU recomendadas: no se especifican; el modelo está diseñado para inferencia en CPU.
- Compatibilidad con GPU de consumo: sí, por tamaño, aunque no se documenta soporte GPU concreto.
- Opciones de despliegue: inferencia en navegador 100 % offline; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 50,2 tok/s en CPU, con una media de 1.862 tokens generados por prompt en la evaluación publicada.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. Se trata de un SLM de nicho (24,4 M de parámetros) especializado en generación de coreografías de scroll para un ecosistema propietario (ModCluster), sin alternativas documentadas en la ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| modcluster-scroll-choreography-v32 | 24,4 M | no disponible | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo genera coreografías de scroll para MotionSites; no es un modelo de propósito general.
- Sin datos de sesgos conocidos, pero al estar entrenado desde cero con un dataset no documentado, no se puede evaluar su comportamiento fuera de dominio.
- Riesgo de alucinación en prompts fuera de su especialidad: no hay evaluación publicada más allá de los 8 prompts de coreografía.
- Longitud de contexto e idiomas soportados no disponibles; no se garantiza un rendimiento multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero la integración depende del ecosistema ModCluster y su SDK.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- No se documentan mecanismos de seguridad, filtrado de contenido ni garantías de calidad del código generado más allá de la evaluación publicada.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/modcluster-scroll-choreography-v32
- Sitio del proyecto: https://modcluster.com
- SDK open source: https://github.com/davolu/modcluster-sdk
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
