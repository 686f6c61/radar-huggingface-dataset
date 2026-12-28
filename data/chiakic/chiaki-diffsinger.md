# chiakic/chiaki-diffsinger

## Resumen

CHiAKi es un voicebank de síntesis de voz cantada basado en DiffSinger (OpenVPI) y distribuido para OpenUtau, construido a partir de la voz de Suzukaze Chiaki. Lo desarrolla el autor chiakic y se publica en Hugging Face como `chiakic/chiaki-diffsinger`, con un repositorio de 3,6 GB que incluye el voicebank empaquetado (`Chiaki.zip`) y sus recursos asociados. El modelo resuelve la generación de voces cantadas multilingües de alta calidad sin coste, con un vocoder propio (chiaki_vocoder 2026.12.2, NSF-HiFiGAN entrenado desde cero bajo Apache-2.0).

La relevancia actual del proyecto radica en su cobertura lingüística: 28 idiomas en total, de los cuales 13 están entrenados (japonés, chino, inglés, coreano, francés, español, italiano, portugués, alemán, ruso, polaco, ucraniano y tailandés), 2 cuentan con fonemizadores dedicados (finés y latín eclesiástico) y 13 se construyen a partir de fonemas existentes con mayor acento (bielorruso, búlgaro, macedonio, serbocroata, lao, catalán, gallego, indonesio, malayo, esperanto, suajili, hawaiano y maorí).

La versión más reciente es la v1.8.3, publicada el 23 de diciembre de 2026. El proyecto es gratuito y permite el uso comercial de las obras generadas con atribución, lo que lo hace atractivo para productores musicales, desarrolladores de juegos y creadores de contenido que necesitan una voz cantada sintética con cobertura multilingüe amplia y términos de uso relativamente permisivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiffSinger (OpenVPI) sobre OpenUtau; vocoder NSF-HiFiGAN entrenado desde cero (chiaki_vocoder 2026.12.2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 28: ja, zh, en, ko, fr, es, it, pt, de, ru, pl, uk, th, fi, la, be, bg, mk, hbs, lo, ca, gl, id, ms, eo, sw, haw, mi |
| Licencia | chiaki-voicebank-terms (license: other); vocoder bajo Apache-2.0 |
| Formato de pesos | Paquete de voicebank para OpenUtau (`Chiaki.zip`); formato de pesos interno no disponible |

## Arquitectura y entrenamiento

CHiAKi se construye sobre el motor DiffSinger de OpenVPI, un sistema de síntesis de voz cantada basado en modelos de difusión que operan sobre representaciones acústicas y de variación de tono. El voicebank se integra en OpenUtau como cantante seleccionable ("CHiAKi v1.8.3", con carpeta interna `Chiaki`). El vocoder empleado es chiaki_vocoder 2026.12.2, un NSF-HiFiGAN entrenado desde cero y publicado bajo licencia Apache-2.0.

La model card no detalla el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se documentan innovaciones de uso: mezcla de voces (voice blending), ataques limpios en vocales iniciales de frase, silencio en silencios, corrección espectral y claridad integradas sin postprocesado adicional. Los pasos de render recomendados son Acoustic 20, Variance 40 y Pitch 10; el desplazamiento de tono (SHFC) funciona pero debe mantenerse por encima de −7 semitonos; la curva de género (GENC) permite una voz masculina, con valores en torno a +42 para una voz de chico ligera y hasta +100 para una más grave. El rango de voz recomendado es C3–G5, con G#2–B2 y G#5 utilizables y desaconsejado por encima de G#5.

## Capacidades

- Síntesis de voz cantada multilingüe en 28 idiomas, con mejor calidad en japonés, inglés y chino.
- Fonemizadores dedicados para finés y latín eclesiástico mediante plugins de DiffSinger.
- Fonemizadores "Chiaki Extra Languages" (una DLL por idioma) para los 13 idiomas construidos por recombinación de fonemas.
- Voice blending y ajuste de género (GENC) para obtener timbres masculinos o femeninos.
- Desplazamiento de tono (SHFC) con límite práctico recomendado por encima de −7 semitonos.
- Ataques limpios en vocales iniciales de frase y silencio en silencios, integrados sin postprocesado.
- Corrección espectral y de claridad incorporadas.
- Compatibilidad con OpenUtau-Chiaki, build de OpenUtau con el voicebank y todos sus fonemizadores preinstalados.
- Uso como guía vocal para conversión posterior con RVC u otros modelos de conversión de voz.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: es exclusivamente un modelo de síntesis de voz cantada.

## Casos de uso

- Producción musical independiente: el voicebank permite generar pistas vocales en 13 idiomas entrenados directamente en OpenUtau, con render configurado (Acoustic 20, Variance 40, Pitch 10) y sin postprocesado obligatorio.
- Localización de canciones a varios idiomas: con 28 idiomas disponibles, un mismo tema puede adaptarse a japonés, inglés, chino, español, catalán, gallego o suajili cambiando el fonemizador de DiffSinger en la pista.
- Doblaje y guía vocal para conversión con RVC: las obras generadas con CHiAKi pueden publicarse o venderse, y su uso como guía vocal para convertir a otra voz está permitido siempre que se indique como "Guide Vocal: CHiAKi (DiffSinger)".
- Integración en videojuegos y aplicaciones: los términos permiten incrustar el voicebank en juegos, apps y editores de voz cantada y distribuir el conjunto, cobrando por la obra pero no por el voicebank aislado.
- Creación de contenido y publicidad: las obras pueden publicarse y monetizarse (anuncios, ingresos por publicidad, encargos) con atribución en cualquier formato, por ejemplo "Vocal: CHiAKi (DiffSinger)".
- Investigación en síntesis de voz: es posible entrenar nuevos modelos sobre audio generado con CHiAKi y publicarlos gratuitamente para uso de investigación y no comercial, contactando previamente para usos comerciales.
- Merchandising y obras derivadas de personaje: círculos doujin e individuos pueden crear y vender merchandising derivado; las empresas y ventas a gran escala deben contactar previamente con el equipo.
- Composiciones multilingües con mezcla de timbres: usando GENC y voice blending se obtienen voces masculinas (por ejemplo +42 para voz de chico ligera) o más graves (hasta +100) dentro del rango recomendado C3–G5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el proyecto se distribuye como voicebank para escritorio dentro de OpenUtau, no como servicio de inferencia en la nube.
- Opciones de despliegue: OpenUtau (instalación de `Chiaki.zip` mediante arrastre o Tools → Install Singer) y OpenUtau-Chiaki, build precompilada con el voicebank y todos los fonemizadores incluidos.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio en Hugging Face: 3,6 GB, repartido entre el voicebank empaquetado y recursos asociados.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| CHiAKi v1.8.3 (DiffSinger) | Voicebank DiffSinger para OpenUtau | 28 | chiaki-voicebank-terms; uso comercial de obras con atribución | Hugging Face y GitHub (OpenUtau-Chiaki) |
| Alternativas DiffSinger públicas | Voicebanks DiffSinger para OpenUtau | No disponible | Variable según autor | No disponible en la información proporcionada |
| Alternativas UTAU | Voicebanks UTAU | No disponible | Variable según autor | No disponible en la información proporcionada |

No se dispone en la información proporcionada de datos concretos de modelos comparables de la misma categoría (mismos parámetros, mismo contexto o misma tarea) para construir una comparativa cuantitativa fiable. La comparativa anterior se limita a describir la categoría y la disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el timbre está fijado a un único personaje (Suzukaze Chiaki), con variaciones limitadas mediante GENC y voice blending.
- Riesgo de alucinación: no aplica en el sentido habitual de los modelos de lenguaje, pero sí existen limitaciones de inteligibilidad y naturalidad en los 13 idiomas "built from existing phonemes", que presentan un acento más marcado.
- Limitaciones de rango vocal: recomendado C3–G5; G#2–B2 y G#5 son utilizables; por encima de G#5 no se recomienda. El desplazamiento de tono (SHFC) debe mantenerse por encima de −7 semitonos.
- Restricciones de licencia: los términos siguen la versión más reciente en chiaki.ch y, en caso de discrepancia entre traducciones, prevalece la versión china. No se permite extraer los pesos de los archivos del modelo para entrenar, ajustar, fusionar o portar a otros modelos; no se permite vender o distribuir el voicebank por sí solo (debe enlazarse a la página oficial de descarga).
- Restricciones de identidad: no se permite suplantar a CHiAKi oficial o al creador, ni usar el personaje o una adaptación reconocible como identidad continuada propia (VTuber, avatar o persona en redes sociales), independientemente de renombrados, recoloreados o etiquetado como fan work.
- Atribución obligatoria: toda obra debe acreditar a CHiAKi (千亞紀) como voz cantante; si se usa como guía vocal debe indicarse explícitamente. En plataformas de streaming se sugiere usar "千亞紀 CHiAKi" exactamente en el campo de artista o featuring.
- Uso comercial de obras: permitido, incluyendo encargos, juegos, publicidad e ingresos por anuncios; si la obra cobra a sus usuarios, debe notificarse a voice@chiaki.ch.
- Modelos derivados: entrenar nuevos modelos sobre audio de CHiAKi y publicarlos gratis está permitido, pero los derivados son solo para investigación y uso no comercial, salvo contacto previo; sus nombres pueden incluir "CHiAKi" (por ejemplo "CHiAKi-RVC") pero no pueden ser solo "CHiAKi".
- Retrato e icono: tienen reglas propias y el copyright pertenece a shONe; consultar los términos completos antes de reutilizarlos.
- Caveat de producción: la licencia es `other` con nombre `chiaki-voicebank-terms`, no una licencia estándar (MIT, Apache, CC); cualquier integración en producto comercial conviene revisarla con el texto completo en chiaki.ch y `terms.txt` dentro del voicebank.

## Enlaces

- Hugging Face: https://huggingface.co/chiakic/chiaki-diffsinger
- Página oficial, demos y términos completos: https://chiaki.ch/en/character/chiaki
- Términos de uso: https://chiaki.ch/en/character/chiaki#chiaki-terms
- Descarga OpenUtau-Chiaki (build con voicebank y fonemizadores): https://github.com/chiakich/OpenUtau-chiaki/releases/latest
- Fonemizadores Chiaki Extra Languages: https://github.com/chiakich/OpenUtau-chiaki/releases/download/phonemizers-v2/ChiakiPhonemizers.zip
- Voicebank empaquetado en el repo: `./Chiaki.zip` (dentro de https://huggingface.co/chiakic/chiaki-diffsinger)
