# boxock/ZONOS3-Mini

## Resumen

ZONOS3-Mini es un modelo de síntesis de voz (text-to-speech) de código abierto desarrollado por Zyphra, distribuido con licencia Apache 2.0. Su propuesta principal es ofrecer clonación de voz de alta fidelidad y control fino sobre la locución (emoción, ritmo y entonación por palabra) con un coste computacional muy bajo: según el autor, solo 100 millones de parámetros activos, lo que permite inferencia en tiempo real en portátiles, móviles e incluso directamente en navegador mediante WebGPU.

El modelo soporta 43 idiomas, incluyendo castellano, y se distribuye en formatos safetensors y GGUF, con integración en la librería Transformers de Hugging Face a través de la clase `Zonos3MiniForConditionalGeneration` y el procesador `AutoProcessor`. El repositorio de `boxock/ZONOS3-Mini` es una copia espejo del original `Zyphra/ZONOS3-Mini`, mantenida por Boxock por si el repositorio original deja de estar disponible; el trabajo y la licencia pertenecen a sus creadores.

Su relevancia actual radica en que combina clonación de voz y control expresivo con un perfil de recursos muy contenido, lo que lo hace apto para despliegues locales y en el borde, algo poco habitual en modelos de TTS neuronales de calidad alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de síntesis de voz; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | 100 millones (según la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repositorio incluye pesos en formato GGUF); no se detallan niveles concretos de cuantización |
| Idiomas soportados | 43: en, fr, es, de, it, pt, nl, pl, ru, sv, tr, uk, cs, da, fi, el, hu, no, ro, sk, bg, zh, ja, ko, ar, he, vi, id, th, tl, ms, ka, hi, bn, ta, te, mr, gu, kn, ml, pa, or, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo (tipo de red, mecanismo de atención, codificador de voz o diseño del decodificador de audio). Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Sí se documentan aspectos operativos relevantes: el modelo consume texto normalizado, es decir, números, fechas, monedas y unidades escritas como palabras ("12/03/2024" se lee como "december third twenty twenty four"). Esta normalización depende del idioma y reescribe expresiones completas, por lo que el procesador la realiza mediante la librería de Zyphra `zyphra_textnorm` cuando se indica el parámetro `language`; para texto ya en forma hablada se puede pasar `text_normalization=False`. El checkpoint incluye 27 voces predefinidas (`voices/<Nombre>.safetensors`, listadas en `voices/voices.json`), cada una con los códigos de un clip de referencia para clonación.

## Capacidades

- Síntesis de voz (text-to-speech) natural y fiable a partir de texto.
- Clonación de voz a partir de una muestra de audio de referencia.
- Diseño de personajes de voz ajustando edad, acento y textura vocal.
- Control de emoción, ritmo y estilo de locución, incluso a nivel de palabra individual.
- Soporte de 43 idiomas, con cobertura de Europa, Oriente Medio, Asia Oriental, Sudeste Asiático y Asia del Sur.
- Normalización de texto dependiente del idioma (números, fechas, monedas, unidades) mediante `zyphra_textnorm`.
- Ejecución local en navegador mediante WebGPU (sin instalación ni servidor) y en runtimes nativos.
- Integración con Transformers (`Zonos3MiniForConditionalGeneration` y `AutoProcessor`) y disponibilidad vía Zyphra Cloud.
- No se mencionan capacidades de tool calling, agentes, razonamiento multimodal ni vision.

## Casos de uso

- Narración de audiolibros y contenido largo: el control de emoción, ritmo y entrega por palabra permite ajustar la interpretación de cada frase, algo útil en ficción y divulgación donde la entonación importa.
- Doblaje y localización multilingüe: con 43 idiomas y clonación de voz, se puede mantener la voz del hablante original en versiones en castellano, francés, alemán, etc.
- Asistentes de voz en dispositivos locales: al ejecutarse en tiempo real en portátiles y móviles, es adecuado para asistentes embebidos o aplicaciones de escritorio sin dependencia de la nube.
- Videojuegos y modding: el diseño de personajes por edad, acento y textura vocal, junto con el control emocional por palabra, encaja en diálogos dinámicos de NPC.
- Accesibilidad y lectura en voz alta: integración en navegador mediante WebGPU para leer contenido web o documentos sin instalar software, con la voz clonada del usuario.
- Prototipado de interfaces de voz en el navegador: los playgrounds (Voice Studio y Lite) permiten probar clonación y síntesis directamente en el cliente, útil para validar experiencias antes de construir un backend.
- Generación de avisos y locuciones dinámicas: la normalización de fechas, importes y unidades simplifica la lectura automática de datos estructurados en sistemas de megafonía o notificaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la entrada de blog de Zyphra para ver detalles, muestras y evaluaciones, pero no incluye tablas numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card indica 100 millones de parámetros activos y ejecución en tiempo real en teléfonos, portátiles y navegador, pero no ofrece cifras de memoria.
- GPU recomendadas: no disponibles de forma específica; el autor menciona ejecución en dispositivos de consumo (portátiles, móviles) y en navegador con WebGPU, lo que implica compatibilidad con GPU de consumo, aunque no detalla modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, según la afirmación del autor de ejecución en tiempo real en portátiles y móviles; no se enumeran modelos concretos.
- Opciones de despliegue: Transformers (pip install desde el repositorio de GitHub de transformers), pesos en GGUF (compatibles con runtimes de inferencia local tipo llama.cpp/Ollama, aunque la model card no los nombra explícitamente), runtimes nativos de Zyphra, WebGPU en navegador y Zyphra Cloud como servicio gestionado.
- Latencia y throughput estimados: no disponibles. Se afirma ejecución en tiempo real, pero sin cifras de latencia ni de factor de tiempo real (RTF).

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos alternativos comparables (parámetros, contexto, rendimiento, licencia o disponibilidad) con los que establecer una comparativa rigurosa. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; los modelos de TTS multilingües pueden presentar sesgos de acento, género y calidad desigual entre idiomas.
- Riesgo de alucinación: en TTS no se produce alucinación de contenido en el sentido de texto generado, pero sí posibles artefactos de audio, errores de pronunciación o derivas en la prosodia; no se cuantifican.
- Limitaciones de idioma: aunque se listan 43 idiomas, no se especifica la calidad relativa por idioma ni si todos tienen el mismo nivel de soporte. La normalización de texto depende del parámetro `language`, por lo que sin él la lectura de números y fechas puede ser incorrecta.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; se debe conservar el aviso de licencia y atribución. La copia espejo de Boxock aclara que el trabajo y la licencia pertenecen a sus creadores originales (Zyphra).
- Caveats para producción: el repositorio herado es un espejo no oficial (0 descargas, 0 likes en el momento de la consulta), por lo que conviene verificar la integridad frente al original `Zyphra/ZONOS3-Mini`; el tamaño del repositorio (32,6 GB) incluye pesos, voces y assets, pero no se detalla el tamaño de cada variante de cuantización.
- Clonación de voz: no se documentan en la información disponible salvaguardas o restricciones de uso sobre clonación de voces de terceros; es un riesgo relevante para producción (consentimiento, deepfakes, legislación de voz sintética).
- Aspectos técnicos no documentados: arquitectura, contexto, niveles de cuantización GGUF, datos de entrenamiento y evaluación. Antes de un despliegue en producción será necesario consultar la documentación original de Zyphra.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/boxock/ZONOS3-Mini
- Hugging Face (original): https://huggingface.co/Zyphra/ZONOS3-Mini
- Paper (arXiv): https://arxiv.org/abs/2611.16525
- Repositorio GitHub: https://github.com/Zyphra/ZONOS3-Mini
- Blog de Zyphra: https://www.zyphra.com/our-work/zonos3-mini
- Zyphra Cloud: https://cloud.zyphra.com/models/zyphra/ZONOS3-Mini
- Zonos Voice Studio (WebGPU): https://zyphra.com/zonos3-mini/localplayground#cast
- Zonos Voice Studio Lite: https://zyphra.com/zonos3-mini/localplayground/lite
- Librería de normalización de texto: https://pypi.org/project/zyphra-textnorm/
- Lista de voces incluidas: https://huggingface.co/Zyphra/ZONOS3-Mini/blob/main/voices/voices.json
- Discord de Zyphra: https://discord.gg/gTW9JwST8q
