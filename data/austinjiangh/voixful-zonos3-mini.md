# AustinJiangH/voixful-zonos3-mini

## Resumen

voixful-zonos3-mini es una conversión del modelo de síntesis de voz ZONOS3-Mini de Zyphra, publicada por AustinJiangH dentro del ecosistema Voixful, un motor de inferencia para Apple Silicon. El modelo original es un sistema text-to-speech multilingüe de 0,89 mil millones de parámetros con salida a 44,1 kHz y 27 voces predefinidas. Esta conversión lo empaqueta en el formato Core AI de Apple para ejecución completamente local en dispositivos con chip Apple Silicon, sin dependencia de servicios en la nube.

La relevancia de esta ficha radica en que demuestra un caso práctico de despliegue on-device de un modelo TTS con arquitectura MoE (mezcla de expertos) mediante cuantización selectiva: expertos a 6 bits, proyecciones de atención y GDN a 8 bits, y decodificador de audio ZAC-1 en fp32 sin cuantizar. El resultado ocupa 1,36 GB y consume aproximadamente 1,1 GB de memoria en ejecución, lo que lo hace viable en hardware de consumo de Apple.

El modelo cubre 40 idiomas, entre ellos castellano, catalán no incluido, euskera no incluido y gallego no incluido, con voces que pueden leer cualquier idioma soportado independientemente del idioma configurado. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, aunque la calidad se validó mediante ida y vuelta con reconocimiento de voz y una escucha manual, no con una evaluación formal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con proyecciones de atención y GDN; decodificador de audio ZAC-1 |
| Parametros totales | 0,89 mil millones (modelo base ZONOS3-Mini) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos MoE a 6 bits palettizados; atención/GDN a 8 bits; grafo fp16 con router de expertos en fp32; decodificador ZAC-1 en fp32 sin cuantizar |
| Idiomas soportados | 40 idiomas: en, fr, de, es, it, pt, ja, zh, ko, ar, bn, bg, cs, da, nl, fi, ka, el, gu, he, hi, hu, id, kn, ms, ml, mr, no, or, pl, pa, ro, ru, sk, sv, tl, ta, te, th, tr, uk, ur, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | Core AI `.aimodel` (directorio); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base ZONOS3-Mini emplea una arquitectura de mezcla de expertos (MoE) combinada con proyecciones de atención y GDN, según se desprende de la receta de cuantización descrita en la model card. El decodificador de audio ZAC-1 genera la波形 de salida a 44,1 kHz. La conversión de Voixful mantiene el router de expertos en fp32 para preservar la precisión de enrutamiento, mientras que los expertos se palettizan a 6 bits y las proyecciones de atención y GDN a 8 bits. El autor indica que la receta original de Zyphra con expertos a 4 bits falló en 2 de 15 frases de prueba, motivo por el cual se mantuvieron los expertos a 6 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card de esta conversión no detalla innovaciones técnicas adicionales más allá de la cuantización selectiva y el empaquetado para Core AI. El grafo se compila en el primer uso, lo que supone unos 30 segundos de carga inicial; tras el calentamiento, la primera emisión de voz se produce en aproximadamente 0,25 segundos.

## Capacidades

- Síntesis de voz multilingüe en 40 idiomas, incluyendo castellano, con salida a 44,1 kHz.
- 27 voces predefinidas (stock voices); cualquier voz puede leer cualquier idioma soportado.
- Ejecución completamente local en Apple Silicon mediante el motor Voixful, sin conexión a red.
- Generación de audio con latencia baja tras el calentamiento: aproximadamente 0,22× tiempo real en un M5 Pro (11,3 segundos de voz en 2,45 segundos).
- No incluye clonación de voz a partir de un clip de referencia en esta versión.
- No incluye control de emoción, steering ni controles a nivel de palabra.
- No incluye edición de voz.
- No realiza normalización de texto: los números y abreviaturas se leen tal como están escritos.

## Casos de uso

- Síntesis de voz en aplicaciones macOS nativas: integración mediante el motor Voixful 0.4.0 o superior para generar audio local en apps de Apple Silicon, aprovechando la licencia Apache-2.0 y la ausencia de dependencias de red.
- Lectura de documentos y artículos en catalán no incluido pero sí en castellano y otros 39 idiomas: el modelo puede narrar texto largo con una voz consistente, aunque requiere preprocesar números y abreviaturas antes de la síntesis.
- Asistentes de accesibilidad: generación de voz para lectores de pantalla o interfaces de voz en tiempo real, con latencia de primera emisión de aproximadamente 0,25 segundos tras el calentamiento y consumo de memoria de unos 1,1 GB.
- Prototipado de interfaces conversacionales: desarrollo de agentes de voz locales para pruebas de concepto en macOS, usando las 27 voces predefinidas para simular distintos perfiles sin necesidad de clonación.
- Generación de audio para contenido multilingüe: producción de pistas de voz en varios idiomas con una misma voz, útil para demos, vídeos internos o material de formación, siempre que se validen las frases cortas por el riesgo de truncamiento.
- Investigación en TTS on-device: estudio de recetas de cuantización selectiva (6 bits en expertos, 8 bits en atención) y su impacto en calidad, usando el modelo como referencia reproducible en Apple Silicon.
- Pruebas de integración en pipelines de audio: evaluación de latencia y throughput en distintos chips Apple para dimensionar despliegues de TTS local en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de rendimiento en hardware: aproximadamente 0,22× tiempo real en un M5 Pro (GPU), 11,3 segundos de voz generados en 2,45 segundos, primera emisión de voz a los 0,25 segundos tras calentamiento, 1,1 GB de memoria y 30 segundos de compilación inicial de grafos.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1,1 GB en ejecución según medición del autor en M5 Pro.
- GPU recomendadas: Apple Silicon con GPU integrada; el autor midió en un M5 Pro. No se dispone de datos para A100, H100 ni RTX 4090, ya que el formato Core AI está orientado a Apple Silicon.
- Cabe en hardware de consumo Apple: sí, en chips Apple Silicon con macOS 27 o superior.
- Opciones de despliegue: motor Voixful 0.4.0 o superior; el repositorio se descarga como directorio `zonos3-mini-e6m8-fp16-r3.aimodel`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: aproximadamente 0,22× tiempo real en M5 Pro (GPU) tras calentamiento; primera emisión de voz en unos 0,25 segundos; carga inicial de unos 30 segundos por compilación de grafos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base ZONOS3-Mini de Zyphra es la referencia directa, pero no se han facilitado sus especificaciones completas ni las de alternativas de la misma categoría (TTS on-device multilingüe). No disponible.

## Limitaciones y advertencias

- El texto se lee tal como está escrito: no hay normalización de números ni abreviaturas, lo que puede producir lecturas incorrectas en textos con cifras o siglas.
- Textos muy cortos (una o dos palabras, como "Yes.") suelen salir distorsionados; el modelo limita la duración a unos 2 segundos en esos casos. Las frases cortas dentro de textos más largos funcionan correctamente.
- La opción de idioma solo selecciona la voz por defecto; cualquier voz puede leer cualquier idioma, pero las voces inglesas que leen japonés con muchos kanji a veces se detienen antes de terminar.
- No incluye clonación de voz, control de emoción o steering, controles a nivel de palabra ni edición de voz en esta versión.
- La calidad se validó mediante ida y vuelta con reconocimiento de voz (inglés, alemán, castellano, francés, japonés) y una pasada de escucha manual, no mediante una evaluación formal.
- Requiere macOS 27 en Apple Silicon y Voixful 0.4.0 o superior; no es desplegable en otras plataformas con este formato.
- Riesgo de alucinación no aplica de forma directa a un modelo TTS, pero sí existe riesgo de pronunciación incorrecta o truncamiento en textos no normalizados.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con atribución a Zyphra y a la conversión de Voixful.

## Enlaces

- [Hugging Face: AustinJiangH/voixful-zonos3-mini](https://huggingface.co/AustinJiangH/voixful-zonos3-mini)
- [Modelo base: Zyphra/ZONOS3-Mini](https://huggingface.co/Zyphra/ZONOS3-Mini)
- [Repositorio del motor Voixful](https://github.com/AustinJiangH/voixful)
