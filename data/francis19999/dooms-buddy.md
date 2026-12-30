# francis19999/dooms-buddy

## Resumen

Dooms Buddy es una aplicación para Android que integra un asistente de IA offline orientado a emergencias: primeros auxilios, agua, inundaciones, reparaciones, brújula y mapas sin conexión de Kerala (India). El modelo subyacente parte de Qwen3.5 0.8B de la plantilla Qwen, entrenado adicionalmente para esta aplicación, y el motor de inferencia es llama.cpp. El repositorio aloja el artefacto instalable (DoomsBuddy.apk, unos 624 MB) y ocupa 1.0 GB en total.

Su relevancia práctica reside en la combinación de un modelo pequeño (0.8B parámetros) con una app offline para dispositivos Android de 64 bits con Android 9 o superior, pensada para escenarios sin conectividad. No hay información pública sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni el proceso de alineación.

La licencia del repositorio se declara como "other" y no se detalla el texto de la misma; la model card sí acredita las licencias de los componentes: el modelo Qwen3.5 0.8B bajo Apache-2.0, llama.cpp bajo MIT, MapLibre GL JS bajo BSD-3-Clause y Noto Sans bajo OFL. El contenido de la biblioteca procede de Wikipedia, Wikibooks y Appropedia (CC BY-SA 4.0), autores de Stack Exchange (CC BY-SA), MedlinePlus y manuales del ejército estadounidense y otras páginas del gobierno de EE. UU. (dominio público); los mapas provienen de OpenStreetMap (ODbL) y OpenMapTiles (CC BY 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3.5 0.8B; arquitectura interna no detallada en la model card |
| Parametros totales | 0.8B (modelo base Qwen3.5 0.8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye como APK empaquetado; el modo de cuantizacion no se especifica) |
| Idiomas soportados | no disponible |
| Licencia | other (modelo base Qwen3.5 0.8B: Apache-2.0) |
| Formato de pesos | APK de Android (DoomsBuddy.apk, ~624 MB); formato de pesos interno no disponible |

## Arquitectura y entrenamiento

La model card indica que el modelo es Qwen3.5 0.8B, desarrollado por el equipo Qwen bajo licencia Apache-2.0 y entrenado posteriormente para esta aplicación. No se detallan el número de tokens adicionales usados en ese entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otra fase de alineación. El motor de inferencia es llama.cpp (MIT), lo que sugiere ejecución local en CPU/GPU móvil mediante cuantización, aunque el formato de pesos y el nivel de cuantización no se especifican.

La biblioteca de contenido del asistente se apoya en fuentes citadas por página: contribuciones de Wikipedia, Wikibooks y Appropedia (CC BY-SA 4.0), Stack Exchange (CC BY-SA), MedlinePlus, manuales del ejército estadounidense y otras páginas gubernamentales en dominio público. La parte de cartografía usa MapLibre GL JS y datos de OpenStreetMap/OpenMapTiles, con descarga de distritos desde la sección Updates de la app.

## Capacidades

- Asistencia en emergencias y primeros auxilios mediante generación de texto offline.
- Contenido de referencia sobre agua, inundaciones y reparaciones, basado en las fuentes citadas en la app.
- Brújula y mapas offline de Kerala con descarga de distritos desde la app.
- Ejecución 100% sin conexión tras la preparación inicial del modelo.
- No se documentan capacidades de tool calling, function calling, uso de agentes o razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de pensamiento (etiquetas think).
- Cobertura multilingüe no especificada en la información disponible.

## Casos de uso

- Primeros auxilios sin cobertura: el asistente consulta páginas de primeros auxilios empaquetadas en la app sin necesidad de internet, útil en zonas de Kerala con poca cobertura; la app remite al 112 en caso de emergencia real.
- Preparación ante inundaciones: el modelo responde con material de referencia sobre inundaciones descargado en la biblioteca local, consultable en dispositivos Android 9+ de 64 bits.
- Consulta sobre potabilización y gestión de agua: usa las fuentes de referencia (MedlinePlus, manuales gubernamentales) incluidas en la app para responder dudas prácticas.
- Guía de reparaciones: el contenido procedente de Stack Exchange y manuales en dominio público permite responder preguntas sobre reparaciones domésticas en entornos rurales.
- Oriente y mapas offline de Kerala: la brújula y la cartografía de MapLibre con datos de OpenStreetMap/OpenMapTiles permiten navegar sin red, con descarga previa de cada distrito.
- Instalación en dispositivos de reparto: el APK de 624 MB se instala manualmente en Android 9 o superior; tras la primera ejecución que prepara el modelo, la app funciona sin internet.
- Referencia educativa offline: como biblioteca consultable con atribución de fuentes por página en dispositivos con almacenamiento limitado (el repositorio completo ocupa 1.0 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Dispositivo: Android de 64 bits, Android 9 o superior (requisito explícito de la app).
- VRAM estimada para inferencia: no disponible; el paquete APK completo ocupa unos 624 MB y el repositorio 1.0 GB.
- GPU recomendadas: no disponible; la app está dirigida a teléfonos Android y no se documentan aceleradores específicos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: aplicación Android con motor llama.cpp (MIT); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; la card indica que la primera apertura requiere esperar a que la app prepare la IA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dooms Buddy (Qwen3.5 0.8B ajustado) | 0.8B | no disponible | other (base Apache-2.0) | APK Android, test |
| Qwen3.5 0.8B (modelo base) | 0.8B | no disponible | Apache-2.0 | Modelo publicado por Qwen |
| No se identifican otras alternativas comparables en la información disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La app se declara como versión de prueba ("Test version"), solo para Android de 64 bits con Android 9 o superior.
- No es un dispositivo médico: la propia model card advierte de que la app no es un médico y que sus páginas y avisos no han sido revisados por un profesional sanitario; en una emergencia hay que llamar primero al 112.
- Riesgo de alucinación en contenido crítico (primeros auxilios, inundaciones, agua): no se documentan evaluaciones ni controles de calidad del ajuste.
- Sesgos y cobertura: la biblioteca y los mapas están centrados en Kerala (India); no se especifican idiomas soportados.
- Licencia "other" sin texto detallado: restricciones de uso comercial del ajuste no determinadas; los componentes heredan licencias específicas (Apache-2.0 para el modelo base, MIT para llama.cpp, BSD-3-Clause para MapLibre, OFL para Noto Sans, CC BY-SA 4.0, CC BY-SA y ODbL para contenido y mapas), que exigen atribución y, en algunos casos, compartir bajo la misma licencia.
- No hay información sobre contexto máximo, cuantización ni rendimiento en producción.
- El modelo es pequeño (0.8B): no se documentan capacidades de tool calling, agentes o visión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/francis19999/dooms-buddy
- APK de instalación: https://huggingface.co/francis19999/dooms-buddy/resolve/main/DoomsBuddy.apk
