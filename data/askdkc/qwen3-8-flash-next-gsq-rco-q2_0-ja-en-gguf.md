# askdkc/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-JA-EN-GGUF

## Resumen

Qwen3.8-Flash-Next GSQ-RCO Q2_0 JA-EN es una cuantización GGUF de 2 bits derivada de la versión abliterated de SC117, que a su vez parte de Qwen3.8-Flash-Next, un modelo de la familia Qwen con 176.943.899.520 parámetros totales según los datos de safetensors del repositorio. La ficha la publica el usuario askdkc y su propósito declarado es ofrecer una variante conversacional optimizada para japonés e inglés que funcione en Apple Silicon a través del runtime Strata, con compatibilidad adicional con llama.cpp.

El modelo incorpora la revisión R3, que ajusta 224 filas de la capa de salida y la plantilla de chat embebida para mitigar dos patologías concretas: la repetición de la misma frase durante tareas de traducción y la repetición de líneas o funciones durante la generación de código. Además, permite razonar internamente en chino y responder en el idioma solicitado, con preferencia por el japonés cuando el idioma de la pregunta no es identificable.

La relevancia de esta ficha es doble: por un lado, demuestra la viabilidad de ejecutar un modelo de casi 177.000 millones de parámetros en formato de 2 bits (66,8 GB en dos shards) sobre hardware de consumo Apple Silicon; por otro, ilustra el ecosistema de derivados comunitarios sobre modelos Qwen, con cuantizaciones de ISTA-DASLab y ajustes de alineación no oficiales (abliteration) que alteran el comportamiento del modelo original.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8-Flash-Next), con proyector de visión opcional |
| Parametros totales | 176.943.899.520 |
| Parametros activos | No aplica (no es MoE según los datos disponibles) |
| Longitud de contexto | 65.536 tokens (64k) en la configuración de Strata documentada |
| Tipos de cuantizacion | Q2_0 (2 bits, cuantización ISTA-DASLab); proyector de visión en BF16 |
| Idiomas soportados | Japonés (ja) e inglés (en); razonamiento interno en chino |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | GGUF (dos shards, 66,8 GB en total) más mmproj BF16 opcional (0,91 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de identificarla como parte de la familia Qwen3.8-Flash-Next y de que la cuantización Q2_0 procede de ISTA-DASLab, publicada bajo aviso Apache 2.0. El repositorio base de SC117 es una versión abliterated, es decir, con las direcciones de rechazo eliminadas del modelo original, lo que modifica el comportamiento de alineación respecto a Qwen3.8-Flash-Next. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovación documentada por el autor es la revisión R3, que actualiza 224 filas de la capa de salida y la plantilla de chat embebida. Este ajuste busca corregir repeticiones en traducción y en generación de código, y permitir que el modelo razone en chino mientras responde en japonés o inglés. El paquete para Strata incluye un script de empaquetado (`iq_pack.py`) que genera artefactos densos y de expertos nativos, lo que sugiere que el runtime explota alguna estructura interna del modelo, aunque la model card no lo detalla.

## Capacidades

- Generación de texto conversacional multi-turno en japonés e inglés.
- Razonamiento interno en chino con respuesta en el idioma solicitado por el usuario.
- Traducción de capturas de pantalla e imágenes mediante el proyector de visión BF16 opcional.
- Generación de código, incluyendo llamadas a herramientas en peticiones largas (probado con una solicitud reconstruida de 57.000 tokens).
- Selección automática de idioma: responde en japonés a preguntas en japonés y en inglés a preguntas en inglés; si no puede determinar el idioma, usa japonés.
- Funcionamiento sin system prompt específico en Strata.
- Compatibilidad con llama.cpp en compilaciones que soporten Flash-Next GSQ-RCO.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo cabe en 66,8 GB en dos shards GGUF y se ejecuta con Strata en un Mac mini M6 de 32 GB según las pruebas del autor, lo que permite desplegar un asistente privado sin conexión a servicios externos.
- Traducción japonés-inglés de documentación e interfaces: la revisión R3 corrige la repetición de frases durante la traducción, lo que lo hace adecuado para traducir capturas de pantalla y textos cortos de forma iterativa.
- Generación de código en entornos con restricciones de red: al ejecutarse localmente con llama.cpp o Strata, puede integrarse en flujos de desarrollo sin enviar código propietario a terceros.
- Automatización de tareas multi-paso con llamadas a herramientas: el modelo completó una llamada a herramienta tras una petición de 57.000 tokens en las pruebas del autor, lo que indica capacidad para agentes de contexto largo.
- Atención al cliente bilingüe en japonés e inglés: la selección automática de idioma y la ventana de 64k tokens permiten gestionar conversaciones con historial extenso sin degradación inmediata.
- Procesamiento de imágenes con texto en japonés o inglés: el proyector de visión BF16 opcional permite extraer y traducir texto de capturas, útil en herramientas de accesibilidad o digitalización de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente comprobaciones cualitativas: en llama.cpp sobre CPU, con ocho prompts seleccionados donde el modelo original respondía en chino, la variante JA-EN respondió en japonés dos veces y en inglés seis veces con decodificación greedy y thinking desactivado. El autor advierte explícitamente que se trata de una comprobación de selección de idioma, no de un benchmark de calidad general, y que estos resultados corresponden a la revisión anterior no abliterated, no a esta derivada de SC117.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 66,8 GB para los dos shards GGUF en Q2_0, más 0,91 GB si se usa el proyector de visión BF16.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (confirmado el arranque en un Mac mini M6 de 32 GB con contexto de 65.536 tokens y ambos shards); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: en Apple Silicon con memoria unificada amplia sí; en GPUs discretas de consumo (RTX 4090 con 24 GB) no cabe el modelo completo en Q2_0.
- Opciones de despliegue: Strata Terminal en Apple Silicon (con empaquetado mediante `iq_pack.py`) y llama.cpp en compilaciones que soporten Flash-Next GSQ-RCO.
- Latencia y throughput: no disponibles. El autor no publica métricas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (askdkc, Q2_0 JA-EN) | 176.943.899.520 | 65.536 tokens (config. Strata) | Q2_0 GGUF | qwen-community-1.0 | Hugging Face, 1.519 descargas |
| SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF | No disponible | No disponible | GGUF | No disponible | Hugging Face (modelo base) |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | No disponible | No disponible | Q2_0 GGUF | Apache 2.0 (aviso de cuantización) | Hugging Face |
| Qwen/Qwen3.8-Flash-Next | No disponible | No disponible | Pesos originales | Qwen Community License 1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La versión abliterated elimina los mecanismos de rechazo del modelo original, por lo que puede generar contenido que Qwen3.8-Flash-Next rechazaría; no es apta para despliegues públicos sin filtros adicionales.
- La cuantización a 2 bits (Q2_0) degrada la calidad respecto a los pesos originales; el autor no publica métricas de esa pérdida.
- Las pruebas del autor detectaron errores en traducciones al inglés de modismos chinos y un fragmento de JavaScript incompleto, lo que indica fragilidad en tareas de traducción idiomática y generación de código complejo.
- El soporte de idiomas se limita a japonés e inglés en la respuesta, aunque el razonamiento interno sea en chino; no se documentan otros idiomas.
- La licencia qwen-community-1.0 impone condiciones de uso comercial que deben revisarse antes de un despliegue en producción; el repositorio incluye el archivo LICENSE correspondiente.
- El modelo está optimizado para Strata en Apple Silicon; el soporte en llama.cpp requiere compilaciones específicas que incluyan Flash-Next GSQ-RCO, lo que limita la portabilidad.
- El rendimiento en GPUs discretas no está documentado y el tamaño en Q2_0 (66,8 GB) impide su ejecución en tarjetas de consumo convencionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual para esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/askdkc/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-JA-EN-GGUF
- Modelo base (SC117 abliterated): https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantización ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Fuente del proyector de visión: https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF/blob/90a3350cd800ec1fe0d1660a38414ad9e985782f/mmproj-Qwen3.8-Flash-Next-BF16.gguf
- Revisión anterior del repositorio: https://huggingface.co/askdkc/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-JA-EN-GGUF/tree/a9cb816b55b454c5eb9310251c7990fbe289cfe5
