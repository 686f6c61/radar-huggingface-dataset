# KBhagwat/chatterbox

## Resumen

Chatterbox es un modelo de texto a voz (TTS) de código abierto desarrollado por Resemble AI, publicado bajo licencia MIT. La versión Multilingual V3 es un modelo de propósito general que soporta 23 idiomas y mantiene un tamaño de 0,5B parámetros, con un backbone basado en Llama. Está diseñado para clonación de voz zero-shot, control de exageración emocional y generación de habla multilingüe estable, reduciendo alucinaciones y repeticiones respecto a versiones anteriores.

El modelo resuelve el problema de la síntesis de voz multilingüe con identidad de hablante consistente entre idiomas, algo crítico para localización, agentes conversacionales y doblaje. Frente a sistemas cerrados como ElevenLabs, Chatterbox se posiciona como alternativa abierta con calidad competitiva en evaluaciones ciegas, y es de los primeros TTS abiertos en incorporar control de intensidad emocional.

La relevancia actual radica en su licencia permisiva (MIT), su tamaño contenido (0,5B) que permite despliegue en hardware modesto, y la disponibilidad de finetunes específicos por idioma (chino, español de España, español latinoamericano, portugués de Brasil, portugués de Portugal e hindi) dentro del llamado Single Language Pack.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en backbone Llama (0,5B) para TTS |
| Parámetros totales | 0,5B (500M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | 23: árabe, danés, alemán, griego, inglés, español, finlandés, francés, hebreo, hindi, italiano, japonés, coreano, malayo, neerlandés, noruego, polaco, portugués, ruso, sueco, suajili, turco, chino |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 13,9 GB; presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

Chatterbox emplea un backbone tipo Llama de 0,5B parámetros adaptado para síntesis de voz. La generación se apoya en inferencia guiada por alineamiento (alignment-informed inference), lo que aporta estabilidad y reduce derivas en la salida. El modelo incorpora control de exageración emocional mediante un parámetro `exaggeration` y clasificador libre de guía (`cfg`), permitiendo modular la expresividad del habla generada.

El entrenamiento se realizó sobre 0,5 millones de horas de datos limpios según la model card. No se detallan la composición exacta del dataset ni si hubo etapas de RLHF o DPO. Las salidas incorporan marcas de agua (watermarking), y se incluye un script de conversión de voz. La versión V3 mejora la similitud de hablante entre idiomas y reduce alucinaciones, continuaciones no deseadas y repeticiones respecto a V2.

## Capacidades

- Síntesis de texto a voz multilingüe en 23 idiomas.
- Clonación de voz zero-shot a partir de una muestra de referencia.
- Control de exageración emocional e intensidad mediante parámetros ajustables.
- Ajuste de clasificador libre de guía (`cfg`) para modular ritmo y expresividad.
- Conversión de voz (voice conversion) mediante script incluido.
- Generación de habla estable con inferencia guiada por alineamiento.
- Salidas con marca de agua para trazabilidad.
- Finetunes específicos por idioma y variante regional (español de España, español latinoamericano, portugués de Brasil, portugués de Portugal, chino, hindi).
- No se documentan capacidades de tool calling, agentes ni visión; es un modelo exclusivamente de TTS.

## Casos de uso

- Doblaje y localización de vídeo: un mismo hablante puede mantener su identidad vocal en varios idiomas gracias a la clonación cross-lingüe y a la mejora de similitud de hablante de V3, lo que simplifica la producción de contenido multilingüe.
- Agentes conversacionales y asistentes de voz: el modelo permite generar respuestas habladas con latencia baja y control de expresividad, integrándose en pipelines de agentes que requieren TTS en tiempo cuasi real.
- Audiolibros y narración: el control de exageración y `cfg` permite ajustar el tono narrativo, y la estabilidad de V3 reduce repeticiones y cortes en textos largos.
- Accesibilidad: conversión de texto a voz para lectores de pantalla y aplicaciones de accesibilidad con voces personalizadas clonadas del propio usuario.
- Videojuegos y contenido interactivo: generación de voces de personajes con matices emocionales ajustables y variantes regionales mediante los finetunes del Single Language Pack.
- Publicidad y contenido para redes: creación rápida de locuciones en múltiples idiomas con una sola voz de marca, reduciendo costes de estudio y talento.
- Investigación en TTS: base abierta (MIT) para experimentación en clonación de voz, control emocional y evaluación multilingüe.

## Benchmarks y rendimiento

La model card indica que Chatterbox ha sido comparado con sistemas cerrados como ElevenLabs y resulta preferido en evaluaciones side-by-side según el enlace a Podonos, y que supera a ElevenLabs. Sin embargo, no se proporcionan cifras concretas (MOS, CMOS, WER, similitud de hablante) en la información disponible.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,5B parámetros, la inferencia en FP16 requiere del orden de 1-2 GB para pesos, más overhead de activaciones y del codificador de referencia.
- GPU recomendadas: no especificadas; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4060, RTX 4090, así como A100/H100 para despliegues a escala.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM, aunque no se confirma en la documentación.
- Opciones de despliegue: la librería `chatterbox` es la vía oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (estas herramientas están orientadas a LLM, no a TTS).
- Latencia y throughput: no disponibles para el modelo abierto; Resemble AI cita latencia inferior a 200 ms para su servicio comercial, no para el modelo self-hosted.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Chatterbox Multilingual V3 | 0,5B | 23 | MIT | Control de exageración, clonación zero-shot, watermarking |
| Chatterbox (original) | 0,5B | Inglés | MIT | Solo inglés, controles CFG y exageración |
| Single Language Pack (finetunes) | 0,5B cada uno | 6 finetunes | MIT | Especialización por idioma y variante regional |
| ElevenLabs (cerrado) | no disponible | múltiples | propietaria | Referencia comercial; Chatterbox afirma superarlo en evaluaciones ciegas |

No se dispone de datos comparativos numéricos con otros TTS abiertos (p. ej. XTTS, Bark, Parler-TTS) en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación y repeticiones: aunque V3 lo reduce, la model card reconoce que versiones anteriores eran menos estables; conviene validar salidas en textos largos.
- Sesgos: no se documentan análisis de sesgo por idioma, género o acento; la calidad puede variar entre los 23 idiomas y los finetunes regionales.
- Idiomas de menor recursos: el rendimiento en suajili, malayo o hebreo puede ser inferior al de inglés o español, sin datos públicos que lo cuantifiquen.
- Licencia MIT: permite uso comercial, pero el watermarking de salidas debe tenerse en cuenta para ciertos flujos de producción.
- Clonación de voz: requiere consentimiento y cumplimiento normativo (protección de datos, derechos de imagen y voz); el uso indebido puede facilitar suplantación.
- Formato de pesos y cuantizaciones no documentados: dificulta planificar despliegues con herramientas estándar.
- Repo de 13,9 GB con 0 descargas y 0 likes: modelo reciente y poco validado por la comunidad; conviene verificar integridad y procedencia.
- No apto para tareas de texto, razonamiento o código: es exclusivamente TTS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KBhagwat/chatterbox
- Demo de muestras: https://resemble-ai.github.io/chatterbox_demopage/
- Space Chatterbox: https://huggingface.co/spaces/ResembleAI/Chatterbox
- Space Multilingual V3: https://huggingface.co/spaces/ResembleAI/Chatterbox-Multilingual-TTS-V3
- Evaluación en Podonos: https://podonos.com/resembleai/chatterbox
- Resemble AI: https://resemble.ai
