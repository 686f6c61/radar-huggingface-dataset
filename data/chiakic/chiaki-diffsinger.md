# chiakic/chiaki-diffsinger

## Resumen

CHiAKi es un voicebank de síntesis de voz cantada basado en DiffSinger, distribuido como paquete para OpenUtau y construido a partir de la voz de Suzukaze Chiaki. Lo desarrolla chiakic y se publica en Hugging Face bajo la licencia propia chiaki-voicebank-terms. No es un modelo de lenguaje ni un transformer de texto: es un sistema de síntesis de canto que combina un modelo acústico DiffSinger (OpenVPI), un modelo de varianza y tono, y un vocoder NSF-HiFiGAN entrenado desde cero (chiaki_vocoder 2026.12.1, Apache-2.0).

Su relevancia radica en la cobertura multilingüe: 28 idiomas declarados, de los cuales 13 están entrenados (japonés, chino, inglés, coreano, francés, español, italiano, portugués, alemán, ruso, polaco, ucraniano y tailandés), 2 dependen de fonemizadores dedicados (finés y latín eclesiástico) y 13 se construyen a partir de fonemas existentes con acento más marcado. El paquete completo ocupa 2,7 GB en el repositorio y la versión más reciente es la v1.8.1 (10 de diciembre de 2026).

El modelo está pensado para uso práctico en producción musical y de contenido: permite uso comercial de las obras generadas con atribución, e incluye funciones integradas como voice blending, onsets limpios en vocales iniciales de frase, silencio en silencios de partitura y corrección espectral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiffSinger (OpenVPI) con modelo acústico, modelo de varianza y vocoder NSF-HiFiGAN |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; síntesis por frase/nota) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 28: ja, zh, en, ko, fr, es, it, pt, de, ru, pl, uk, th, fi, la, be, bg, mk, hbs, lo, ca, gl, id, ms, eo, sw, haw, mi |
| Licencia | chiaki-voicebank-terms (vocoder bajo Apache-2.0) |
| Formato de pesos | Paquete `Chiaki.zip` para OpenUtau (no se detalla el formato interno de pesos) |

## Arquitectura y entrenamiento

CHiAKi se apoya en el motor DiffSinger de OpenVPI, un sistema de síntesis de canto basado en difusión que genera la señal acústica a partir de la partitura (notas, letras y curva de tono). El paquete incluye un modelo acústico, un modelo de varianza y el vocoder chiaki_vocoder 2026.12.1, un NSF-HiFiGAN entrenado desde cero y licenciado aparte bajo Apache-2.0. La voz base es la de Suzukaze Chiaki.

No se han publicado en la información disponible datos sobre el número de horas de audio de entrenamiento, la composición del dataset, el número de pasos de difusión ni si hubo etapas de ajuste fino o refuerzo. Sí se documentan parámetros de render recomendados: Acoustic 20, Variance 40 y Pitch 10, además de la advertencia de mantener el tone shift (SHFC) por encima de −7 semitonos. La curva de género (GENC) permite desplazar la voz hacia un timbre masculino, con valores alrededor de +42 para una voz de chico ligera y hasta +100 para una más grave. El rango recomendado de interpretación es C3–G5, con G#2–B2 y G#5 usables y por encima de G#5 no recomendado.

## Capacidades

- Síntesis de voz cantada en 28 idiomas, con mejor calidad en japonés, inglés y chino.
- Fonemizadores dedicados para finés y latín eclesiástico mediante plugins de DiffSinger.
- Fonemizadores adicionales (un DLL por idioma) para bielorruso, búlgaro, macedonio, serbocroata, lao, catalán, gallego, indonesio, malayo, esperanto, suajili, hawaiano y maorí.
- Voice blending integrado para mezclar timbres.
- Onsets limpios en vocales al inicio de frase y silencio automático en silencios de partitura.
- Corrección espectral y claridad integradas, sin postprocesado adicional.
- Control de género mediante curva GENC y de tono mediante SHFC.
- Compatibilidad con OpenUtau como editor y con el build OpenUtau-Chiaki, que incluye el voicebank y todos los fonemizadores.
- No es un modelo de texto: no ofrece generación de lenguaje, razonamiento, código, tool calling ni capacidades de agente.

## Casos de uso

- Producción musical independiente: el voicebank se instala en OpenUtau y se usa como cantante en una pista; permite publicar y vender canciones con atribución, incluidos encargos, videojuegos y publicidad.
- Guía vocal para conversión de voz: se genera una pista con CHiAKi y se convierte a otra voz con RVC u otro modelo de conversión, publicando el resultado con la mención de guía vocal.
- Doblaje y locuciones cantadas multilingües: con 13 idiomas entrenados y fonemizadores adicionales, se pueden producir versiones de una misma canción en japonés, inglés, chino, español, francés, etc.
- Integración en videojuegos y aplicaciones: la licencia permite incrustar el voicebank en juegos, apps y editores de canto y distribuirlo con ellos, cobrando por la obra pero no por el voicebank en sí.
- Creación de contenido para streaming y redes: las obras generadas pueden monetizarse por publicidad y se sugiere registrar el artista como "千亞紀 CHiAKi" para evitar colisiones de nombre.
- Investigación en síntesis de canto: la licencia permite entrenar nuevos modelos con audio generado y publicarlos gratis, con uso derivado restringido a investigación y no comercial.
- Merchandising doujin: particulares y círculos doujin pueden fabricar y vender merchandising derivado del personaje; las empresas y la venta a gran escala requieren contacto previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del paquete (2,7 GB) sugiere que puede ejecutarse en equipos de consumo, pero no se confirma en la documentación.
- Opciones de despliegue: OpenUtau (instalación arrastrando `Chiaki.zip` o mediante Tools → Install Singer) y el build OpenUtau-Chiaki con el voicebank y los fonemizadores integrados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros voicebanks DiffSinger o UTAU en la información proporcionada. Como referencia cualitativa, la propuesta de CHiAKi destaca por cubrir 28 idiomas y por permitir uso comercial gratuito con atribución, pero no hay cifras de parámetros, contexto ni rendimiento para comparar con alternativas concretas.

## Limitaciones y advertencias

- Riesgo de alucinación no aplica como tal, pero la calidad de pronunciación en los 13 idiomas construidos a partir de fonemas existentes es inferior y presenta un acento más marcado.
- Rango vocal limitado: por encima de G#5 no se recomienda; el tone shift debe mantenerse por encima de −7 semitonos.
- La licencia no es estándar: prohíbe extraer los pesos para entrenar, ajustar, fusionar o portar a otros modelos, y prohíbe vender o distribuir el voicebank por separado.
- Los modelos derivados entrenados con audio generado solo pueden publicarse para uso gratuito, de investigación y no comercial; cualquier uso comercial requiere contacto previo.
- El retrato e icono tienen copyright de shONe y no pueden usarse en merchandising ni para expresar apoyo a posiciones políticas o religiosas.
- Si las traducciones de los términos difieren, prevalece la versión en chino.
- El uso comercial de obras generadas exige atribución a CHiAKi (千亞紀) en cualquier formato.
- Para incrustar el voicebank en productos que cobren a sus usuarios hay que notificarlo a voice@chiaki.ch.
- No hay información pública sobre sesgos, datos de entrenamiento ni evaluación objetiva de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/chiakic/chiaki-diffsinger
- Página oficial, demos y términos completos: https://chiaki.ch/en/character/chiaki
- Términos de uso: https://chiaki.ch/en/character/chiaki#chiaki-terms
- Build OpenUtau-Chiaki: https://github.com/chiakich/OpenUtau-chiaki/releases/latest
- Fonemizadores de idiomas extra: https://github.com/chiakich/OpenUtau-chiaki/releases/download/phonemizers-v2/ChiakiPhonemizers.zip
- Contacto para licencias comerciales: voice@chiaki.ch
