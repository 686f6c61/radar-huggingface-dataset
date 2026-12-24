# chiakic/chiaki-diffsinger

## Resumen

CHiAKi es un voicebank de síntesis de voz cantada (singing voice synthesis) para el motor DiffSinger de OpenVPI, distribuido para su uso en OpenUtau. Lo desarrolla el autor chiakic a partir de la voz de Suzukaze Chiaki y está orientado a la producción musical: permite generar voces cantadas con letra y melodía editables en un editor tipo UTAU, sin coste y con permiso de uso comercial de las obras resultantes. La versión publicada en el repositorio es la v1.8.3 (23 de diciembre de 2026) y el repositorio ocupa 3,6 GB.

El modelo cubre 28 idiomas: 13 entrenados (japonés, chino, inglés, coreano, francés, español, italiano, portugués, alemán, ruso, polaco, ucraniano y tailandés), dos que requieren fonemizadores dedicados (finés y latín eclesiástico) y 13 construidos a partir de fonemas ya existentes con un acento más marcado (entre ellos catalán, gallego, bielorruso, búlgaro, macedonio, serbocroata, lao, indonesio, malayo, esperanto, suajili, hawaiano y maorí). Es más sólido en japonés, inglés y chino.

Su relevancia radica en que combina un alcance multilingüe inusual en voicebanks DiffSinger con un vocoder propio entrenado desde cero (chiaki_vocoder 2026.12.2, NSF-HiFiGAN, licencia Apache-2.0) y con una distribución en un único ZIP instalable en OpenUtau, además de una build de OpenUtau con el voicebank y todos sus fonemizadores integrados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiffSinger (OpenVPI) para OpenUtau; vocoder NSF-HiFiGAN (chiaki_vocoder 2026.12.2) entrenado desde cero |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de síntesis cantada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | 28: ja, zh, en, ko, fr, es, it, pt, de, ru, pl, uk, th (entrenados); fi, la (fonemizadores dedicados); be, bg, mk, hbs, lo, ca, gl, id, ms, eo, sw, haw, mi (construidos desde fonemas existentes) |
| Licencia | chiaki-voicebank-terms (licencia propia, "other"); vocoder bajo Apache-2.0 |
| Formato de pesos | voicebank DiffSinger distribuido como `Chiaki.zip` dentro del repositorio (formatos internos no detallados) |

## Arquitectura y entrenamiento

CHiAKi sigue la arquitectura DiffSinger de OpenVPI: un modelo acústico de difusión que genera representaciones vocales a partir de partituras (letra, fonemas, pitch y curvas de varianza), seguido de un vocoder neuronal que convierte esas representaciones en audio. El vocoder incluido es chiaki_vocoder 2026.12.2, un NSF-HiFiGAN entrenado desde cero con licencia Apache-2.0, separado del voicebank en cuanto a términos de uso.

La model card no detalla el número de parámetros, la composición del dataset de entrenamiento, el número de tokens ni si hubo etapas de ajuste con preferencias. Sí documenta que el voicebank incorpora de serie funcionalidades de mezcla de voces (voice blending), ataques limpios en vocales iniciales de frase, silencio en silencios de partitura, claridad y corrección espectral, sin necesidad de posprocesado. Los parámetros de render recomendados son Acoustic 20, Variance 40 y Pitch 10; el desplazamiento de tono (SHFC) funciona pero debe mantenerse por encima de −7 semitonos, y la curva de género (GENC) permite obtener una voz masculina o juvenil (aproximadamente +42 para una voz de chico ligera y hasta +100 para una más grave).

## Capacidades

- Síntesis de voz cantada multilingüe en 28 idiomas con fonemizadores de DiffSinger/OpenUtau.
- Edición de melodía, letra, pitch, varianza y dinámica dentro de OpenUtau.
- Mezcla de voces integrada (voice blending).
- Curva de género (GENC) para modular el timbre entre voz femenina y masculina.
- Desplazamiento de tono (SHFC) con rango práctico hasta −7 semitonos.
- Ataques limpios en vocales iniciales y silencio en silencios, sin postprocesado adicional.
- Vocoder NSF-HiFiGAN propio distribuido bajo Apache-2.0.
- Uso como guía vocal para conversión de voz con RVC u otros modelos de voice conversion.
- No incluye generación de texto, razonamiento, código, visión ni tool calling: es un modelo exclusivamente de síntesis cantada.

## Casos de uso

- Producción musical independiente: componer canciones con voz cantada en japonés, inglés, chino u otros de los idiomas entrenados dentro de OpenUtau, con licencia que permite publicar y vender las obras sin coste.
- Doblaje y versiones alternativas: reinterpretar una canción en otro idioma combinando los 13 idiomas entrenados y los fonemizadores adicionales, ajustando fonemas en el editor.
- Guía vocal para productores: renderizar una voz guía con CHiAKi y convertirla después a otra voz con RVC u otro modelo de conversión, práctica permitida expresamente por los términos siempre que se acredite a CHiAKi como voz guía.
- Integración en videojuegos y aplicaciones: los términos permiten incrustar el voicebank en juegos, apps, editores de canto y servicios en línea y distribuirlo junto a ellos, siempre que no se venda el voicebank por sí solo y se avise a voice@chiaki.ch si la obra cobra a sus usuarios.
- Contenido comercial y publicitario: jingles, cuñas o pistas para anuncios y creadores con monetización por publicidad, ya que las obras pueden publicarse y venderse con acreditación.
- Creación de personajes derivados y merchandising doujin: la licencia permite obras derivadas del personaje para individuos y círculos doujin, con comunicación previa a la empresa en caso de ventas a gran escala o mayoristas.
- Investigación en síntesis cantada: los términos permiten entrenar nuevos modelos con audio generado por CHiAKi y publicarlos de forma gratuita para investigación y uso no comercial.
- Localizaciones de nicho: uso de los idiomas construidos desde fonemas existentes (catalán, gallego, esperanto, suajili, hawaiano, maorí, entre otros) para demos o proyectos con presupuesto cero, asumiendo un acento más marcado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo aporta datos cualitativos y de configuración: rango vocal recomendado C3–G5 (G#2–B2 y G#5 usables, por encima de G#5 no recomendado), ideal con parámetros de render Acoustic 20, Variance 40 y Pitch 10, y SHFC por encima de −7 semitonos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. El repositorio completo ocupa 3,6 GB, pero el voicebank descomprimido y el consumo de memoria no se detallan.
- GPU recomendadas: no disponibles. DiffSinger en OpenUtau se ejecuta habitualmente en hardware de consumo, pero la model card no especifica modelos de GPU.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible.
- Opciones de despliegue: OpenUtau (instalando `Chiaki.zip` con Tools → Install Singer) y la build OpenUtau-Chiaki, que incluye el voicebank y todos sus fonemizadores; también es posible usar el vocoder chiaki_vocoder 2026.12.2 de forma independiente bajo Apache-2.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Comercial en obras | Disponibilidad |
|---|---|---|---|---|---|
| CHiAKi v1.8.3 | Voicebank DiffSinger para OpenUtau | 28 | chiaki-voicebank-terms | Sí, con acreditación | Hugging Face y OpenUtau-Chiaki |
| Otros voicebanks DiffSinger (genéricos) | Voicebank DiffSinger | no disponible | variables, a menudo CC o propias | variable | no disponible |
| Voicebanks UTAU/Vocaloid | Voicebank clásico o comercial | no disponible | variables, Vocaloid es comercial | variable | no disponible |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento frente a alternativas concretas en la información proporcionada. La diferenciación documentada de CHiAKi es el alcance de 28 idiomas, el vocoder propio con licencia Apache-2.0 y un permiso comercial explícito para las obras.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos; la calidad y el acento varían según el idioma, y los 13 idiomas construidos desde fonemas existentes presentan, según el autor, "un acento más fuerte".
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero en síntesis cantada pueden aparecer artefactos o pronunciaciones incorrectas fuera del rango vocal recomendado (por encima de G#5) o con SHFC por debajo de −7 semitonos.
- Rendimiento por idioma: solo 13 idiomas están entrenados y el modelo es más sólido en japonés, inglés y chino; finés y latín eclesiástico dependen de fonemizadores externos; los 13 restantes requieren los fonemizadores "Chiaki Extra Languages".
- Restricciones de licencia: los términos exigen acreditar a CHiAKi (千亞紀) como voz cantante en cualquier formato; prohíben extraer los pesos del modelo para entrenar, ajustar, fusionar o portar a otros modelos; prohíben vender o distribuir el voicebank por sí solo; prohíben impersonar a CHiAKi o al creador; y restringen el uso del retrato y el icono (no en merchandising ni para posicionamientos políticos, religiosos o partidistas).
- Modelos derivados: entrenar nuevos modelos con audio de CHiAKi solo está permitido si se publican gratis para investigación o uso no comercial; el uso comercial exige contactar previamente.
- Distribución en juegos y servicios: se permite incrustar el voicebank pero no cobrar por él aisladamente, y si la obra cobra a sus usuarios hay que comunicarlo a voice@chiaki.ch.
- Prevalencia de idioma legal: si las traducciones de los términos difieren, prevalece la versión en chino.
- Caveat de despliegue: requiere OpenUtau y los fonemizadores de DiffSinger correspondientes; la build OpenUtau-Chiaki simplifica la instalación pero añade dependencia de un binario externo al repositorio.
- El vocoder tiene licencia independiente Apache-2.0 y se puede usar, modificar y redistribuir libremente, lo que conviene tener en cuenta si se separa del voicebank.

## Enlaces

- Hugging Face: https://huggingface.co/chiakic/chiaki-diffsinger
- Página oficial, demos y términos completos: https://chiaki.ch/en/character/chiaki
- Términos de uso: https://chiaki.ch/en/character/chiaki#chiaki-terms
- Descarga del voicebank: `Chiaki.zip` en el repositorio de Hugging Face
- Build OpenUtau-Chiaki: https://github.com/chiakich/OpenUtau-chiaki/releases/latest
- Fonemizadores Chiaki Extra Languages: https://github.com/chiakich/OpenUtau-chiaki/releases/download/phonemizers-v2/ChiakiPhonemizers.zip
- Contacto para licencias y uso comercial: voice@chiaki.ch
