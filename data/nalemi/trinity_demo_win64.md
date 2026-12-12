# nalemi/Trinity_Demo_Win64

## Resumen

Trinity es una demo técnica jugable distribuida por el usuario nalemi en Hugging Face. No se trata de un modelo de lenguaje en sentido estricto, sino de un motor de juego narrativo y framework cognitivo escrito en Rust sobre `egui`, que integra un modelo local, seguimiento determinista del estado de la partida y síntesis de voz neuronal de baja latencia, todo ello sin conexión a internet ni telemetría.

El componente de inferencia es una variante abliterated de Gemma 2 de 9B parámetros, ejecutada mediante un `llama-server` empaquetado con la distribución. El motor conecta las respuestas del modelo con mecánicas de juego deterministas (constantes vitales, inventario, tiradas de habilidad D20) a través de IPC local y las registra en SQLite. La síntesis de voz se realiza con Piper (runtime ONNX) y streaming de audio por frases.

La relevancia de esta ficha es limitada como modelo: el repositorio es una aplicación empaquetada de 19,3 GB con pesos cuantizados incluidos, orientada a Windows x64, con licencia MIT y soporte declarado de inglés y alemán. No hay información publicada sobre el entrenamiento, los datos ni los benchmarks del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: Gemma 2 9B, variante abliterated) |
| Parametros totales | 9B (modelo base Gemma 2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos cuantizados incluidos en el paquete; nivel exacto no disponible |
| Idiomas soportados | Ingles, aleman |
| Licencia | MIT |
| Formato de pesos | No disponible (pesos empaquetados en la distribucion; se ejecuta via `llama-server`) |

## Arquitectura y entrenamiento

El modelo de lenguaje subyacente es Gemma 2 9B en una variante abliterated, es decir, con las direcciones de rechazo eliminadas del espacio de activaciones. Se ejecuta localmente mediante `llama-server`, el servidor de inferencia del ecosistema llama.cpp, empaquetado dentro de la distribución. La arquitectura del transformer corresponde a la de Gemma 2, pero la model card no aporta detalles sobre la composición del dataset, el número de tokens de entrenamiento ni si hubo ajuste por RLHF o DPO en la variante abliterated.

La innovación del proyecto no está en el modelo, sino en la integración: un puente de estado determinista que conecta las salidas del modelo con mecánicas de juego (inventario, constantes vitales, tiradas D20) mediante IPC local y registro en SQLite, y un pipeline de voz con Piper (ONNX) que hace streaming de audio a nivel de frase para reducir la latencia percibida. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional para roleplay y narrativa interactiva.
- Integración con un motor de juego determinista: el modelo propone acciones y el motor valida tiradas D20, inventario y constantes vitales.
- Síntesis de voz neuronal local mediante Piper con streaming por frases.
- Ejecución 100% offline, sin telemetría.
- Soporte de inglés y alemán según los metadatos del repositorio.
- Persistencia del estado de la partida en SQLite.
- No se documenta soporte de tool calling genérico, visión, audio de entrada ni modo de razonamiento explícito.

## Casos de uso

- Prototipado de juegos narrativos offline: el motor permite iterar sobre diálogos y mecánicas sin depender de APIs externas, con el estado de la partida persistido en SQLite.
- Investigación sobre roleplay con modelos abliterated: sirve para estudiar el comportamiento de Gemma 2 9B sin direcciones de rechazo en un entorno controlado y reproducible.
- Evaluación de pipelines de TTS de baja latencia: el streaming de audio por frases con Piper permite medir la latencia percibida en diálogos generados.
- Demostración de integración LLM-mecánicas deterministas: el puente de estado vía IPC es un ejemplo reutilizable para juegos de rol con reglas verificables.
- Desarrollo de asistentes de voz locales en escritorio: la combinación de `llama-server` y Piper sobre Rust/`egui` sirve como base para aplicaciones de escritorio sin conexión.
- Pruebas de despliegue en GPU de consumo: con 6-8 GB de VRAM recomendados, es un banco de pruebas para inferencia cuantizada de un modelo de 9B en Windows.
- Docencia sobre arquitecturas de agentes con estado: el registro en SQLite y las tiradas D20 ejemplifican cómo separar la generación del modelo de la lógica determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6-8 GB recomendados por el autor para inferencia fluida y streaming de audio.
- GPU recomendadas: NVIDIA (modelo y rango exactos no especificados); el autor no detalla modelos concretos.
- GPU de consumo: sí, cabe en tarjetas con 6-8 GB de VRAM; no se especifican modelos como RTX 3060 o RTX 4090.
- Sistema operativo: Windows 10/11 de 64 bits.
- Almacenamiento: unos 8 GB libres tras la extracción; el ZIP descargable pesa aproximadamente 6,4 GB y el repositorio 19,3 GB.
- Opciones de despliegue: `llama-server` empaquetado, Piper (ONNX) para voz y cliente nativo Rust (`egui`). No se documenta compatibilidad con vLLM, TGI, Ollama ni llama.cpp independiente.
- Latencia y throughput: no disponibles; el autor solo afirma latencia casi nula en la respuesta de voz gracias al buffer por frases.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Trinity (Demo Win64) | 9B (Gemma 2 abliterated) | No disponible | MIT | Paquete Windows x64 en HF | Motor de juego + TTS integrados; sin benchmarks |
| Gemma 2 9B (Google) | 9B | 8K tokens (estandar) | Gemma Terms of Use | Pesos en HF, múltiples runtimes | Modelo base original, sin abliteration |
| Llama 3.1 8B | 8B | 128K tokens | Llama 3.1 Community License | Pesos en HF, amplio ecosistema | Alternativa de tamaño similar con contexto mayor |
| Mistral 7B | 7B | 32K tokens | Apache 2.0 | Pesos en HF, amplio ecosistema | Menor tamaño, licencia permisiva |

Los datos de Gemma 2 9B, Llama 3.1 8B y Mistral 7B corresponden a sus especificaciones públicas; la comparación de rendimiento con Trinity no es posible por ausencia de benchmarks publicados.

## Limitaciones y advertencias

- No es un modelo publicable como tal: es una aplicación empaquetada para Windows x64; no se ofrecen pesos sueltos ni pipeline de inferencia estándar.
- La variante abliterated elimina los mecanismos de rechazo, lo que aumenta el riesgo de contenido inapropiado y requiere supervisión en producción.
- No hay información sobre sesgos, datos de entrenamiento ni evaluación de calidad del modelo subyacente.
- Riesgo de alucinación inherente a un modelo de 9B sin benchmarks publicados; el puente determinista mitiga parte del problema en el contexto del juego, no en usos generales.
- Soporte de idiomas limitado a inglés y alemán según los metadatos; el castellano no está declarado.
- La licencia MIT del repositorio no aclara la situación de los pesos de Gemma 2 subyacentes, sujetos a los términos de Google; conviene revisar la compatibilidad antes de un uso comercial.
- Dependencia de Windows x64 y de una GPU NVIDIA; no se documenta soporte para Linux, macOS ni CPU.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validación por parte de la comunidad.
- El repositorio ocupa 19,3 GB, lo que dificulta su manejo en entornos con almacenamiento limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nalemi/Trinity_Demo_Win64
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos del proyecto.
