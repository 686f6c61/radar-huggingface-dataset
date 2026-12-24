# listeningpost/steadystate-eeg

## Resumen

`listeningpost/steadystate-eeg` es el repositorio v0.1 de referencia de SteadyState, un conjunto de bundles de calibración y control conformal de riesgo en línea (online conformal risk control) construidos sobre encoders de EEG congelados. Lo desarrolla Listening Post y no entrena un modelo fundacional desde cero: los bundles se ajustan sobre las embeddings de encoders preentrenados de terceros (CBraMod, LaBraM y universal-brain-base) para tareas de detección de crisis epilépticas y clasificación de fases de sueño.

El repositorio se mantiene únicamente por compatibilidad con la librería `listeningpost-steadystate==0.1.0`; los bundles activos viven ahora en un repositorio por encoder, agrupados en la colección SteadyState. El artefacto ocupa 0.0 GB, no tiene descargas registradas y fue creado en diciembre de 2026, lo que evidencia que es un paquete ligero de pesos ajustados y estadísticas de cohorte, no un modelo de pesos masivos.

Su relevancia radica en la combinación de dos ideas: encoders congelados (lo que abarata el ajuste y hace viable la CPU) y predicción conformal con control de riesgo en línea (lo que aporta garantías de cobertura y calibración bajo deriva de distribución). El propio autor advierte que es un artefacto de investigación, no un dispositivo médico, evaluado retrospectivamente sobre conjuntos de datos públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders de EEG congelados (CBraMod, LaBraM, universal-brain-base) + capa de calibración conformal ajustada |
| Parametros totales | No disponible (el repo pesa 0.0 GB; solo contiene pesos ajustados y estadísticas de referencia) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (depende de la ventana de cada encoder subyacente) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (entrada de señales EEG, no texto) |
| Licencia | Per-folder: `bsd-3-clause` (cbramod/, labram/), `bsd-3-clause` (cbramod-lejepa/), `cc-by-nc-4.0` (universal-brain/, solo uso no comercial) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

SteadyState no entrena un encoder propio. Toma encoders publicados y congelados —`braindecode/cbramod-pretrained`, `braindecode/labram-pretrained` y `facebook/universal-brain-base`— y sobre esas representaciones ajusta una capa de calibración con predicción conformal y control de riesgo en línea, pensada para ejecutarse en CPU y con comportamiento fail-closed (ante incertidumbre, el sistema rechaza la predicción en lugar de emitirla). La variante `cbramod-lejepa/` añade un preentrenamiento auto-supervisado Good-View LeJEPA sobre el encoder CBraMod.

Los bundles se ajustan sobre embeddings de dos conjuntos de datos públicos de PhysioNet: CHB-MIT Scalp EEG (EEG de cuero cabelludo pediátrico con anotaciones de crisis, casos chb01 a chb24) y Sleep-EDF Expanded (75 sujetos, dos noches cada uno, staging de sueño). El preentrenamiento auto-supervisado de `cbramod-lejepa/` utiliza además 249 PSG sin etiquetar del Challenge PhysioNet/CinC 2018 y los conjuntos open resting EEG de OpenNeuro `ds004504` y `ds003775` (CC0 1.0). No se redistribuyen grabaciones, embeddings por ventana ni datos por sujeto: solo pesos ajustados y estadísticas resumen de la cohorte de referencia.

## Capacidades

- Detección de crisis epilépticas (seizure detection) sobre señales EEG de cuero cabelludo.
- Clasificación de fases de sueño (sleep staging) a partir de registros de sueño.
- Predicción conformal con conjuntos de predicción y garantías de cobertura.
- Calibración de riesgo en línea y comportamiento fail-closed ante entradas fuera de distribución.
- Inferencia en CPU sobre encoders congelados, sin reentrenamiento del backbone.
- Ejecución sobre streams EEG grabados (existe un Space interactivo de replay).
- No dispone de generación de texto, visión, audio, tool calling ni capacidades multilingües: la entrada es señal fisiológica.

## Casos de uso

- Monitorización retrospectiva de crisis: usar el bundle CBraMod para generar predicciones calibradas sobre registros CHB-MIT y comparar con las anotaciones clínicas, aprovechando la salida conformal para cuantificar falsos negativos.
- Pipeline de investigación en epilepsia: integrar la librería `steadystate` en cuadernos de análisis para obtener predicciones con cobertura garantizada sin ajustar el encoder.
- Staging de sueño en estudios de cohorte: aplicar el bundle CBraMod-LeJEPA sobre registros Sleep-EDF para clasificar fases con umbrales calibrados.
- Detección de deriva en producción de señales: el control de riesgo en línea permite fijar un nivel de error objetivo y detectar cuándo la señal se aparta de la distribución de calibración (fail-closed).
- Reproducción de benchmarks de EEG: el Space de replay permite reproducir exactamente las ventanas de evaluación sobre streams grabados, útil para auditorías metodológicas.
- Evaluación de transferencia entre encoders: comparar CBraMod, LaBraM y universal-brain sobre la misma cohorte para decidir qué backbone usar en un estudio nuevo.
- Docencia y prototipado: al caber en CPU y no requerir reentrenamiento, sirve para introducir calibración conformal en señales biomédicas en entornos con hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los bundles están diseñados para ejecución en CPU y el repositorio pesa 0.0 GB, por lo que se espera un consumo de memoria muy reducido.
- GPU recomendadas: no aplica; el ajuste y la inferencia se plantean en CPU sobre encoders congelados.
- Compatibilidad con GPU de consumo: sí, en el sentido de que no se requiere GPU; queda fuera de la especificación si los encoders subyacentes se ejecutan en GPU.
- Opciones de despliegue: librería `steadystate` (`listeningpost-steadystate==0.1.0`), Space de Hugging Face de replay y repositorios por encoder.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `listeningpost/steadystate-eeg` (este) | CBraMod, LaBraM, universal-brain | Crisis y sueño con calibración conformal | No disponible | Per-folder (BSD-3 / CC BY-NC 4.0) | Hub, repo v0.1 |
| `listeningpost/steadystate-eeg-cbramod` | CBraMod | Igual que este, solo CBraMod | No disponible | BSD-3-Clause | Hub |
| `listeningpost/steadystate-eeg-labram` | LaBraM | Igual que este, solo LaBraM | No disponible | BSD-3-Clause | Hub |
| `listeningpost/steadystate-eeg-universal-brain` | universal-brain-base | Igual que este, solo universal-brain | No disponible | CC BY-NC 4.0 | Hub |

No es un modelo fundacional autónomo, sino un paquete de calibración: la comparación con modelos generales de texto o imagen no es homogénea y, por ello, se compara contra sus propios hermanos de colección.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un dispositivo médico; no está aprobado para uso clínico.
- Evaluación exclusivamente retrospectiva sobre conjuntos de datos públicos (CHB-MIT, Sleep-EDF, CinC 2018, OpenNeuro ds004504 y ds003775).
- La licencia es no uniforme por carpeta: `universal-brain/` es CC BY-NC 4.0 y prohíbe el uso comercial; el resto es BSD-3-Clause.
- El propio repositorio está marcado como layout v0.1 obsoleto: para trabajo nuevo debe usarse la colección SteadyState por encoder.
- Riesgo de sobreajuste a la cohorte de referencia: las estadísticas de calibración provienen de un número limitado de sujetos y hospitales.
- Al operar en modo fail-closed, puede rechazar predicciones válidas cuando la señal se aparta de la distribución de calibración.
- No existen garantías de sesgo ni evaluación demográfica publicada en la información disponible.
- El seguimiento de citación de los datasets es obligatorio al reutilizar los bundles.
- No se han publicado benchmarks de rendimiento, por lo que no es posible verificar su precisión frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/listeningpost/steadystate-eeg
- CBraMod bundle: https://huggingface.co/listeningpost/steadystate-eeg-cbramod
- CBraMod-LeJEPA bundle: https://huggingface.co/listeningpost/steadystate-eeg-cbramod-lejepa
- LaBraM bundle: https://huggingface.co/listeningpost/steadystate-eeg-labram
- universal-brain bundle: https://huggingface.co/listeningpost/steadystate-eeg-universal-brain
- Colección SteadyState: https://huggingface.co/collections/listeningpost/steadystate-6b21790fd4a8efac09ec80f8
- Space interactivo: https://huggingface.co/spaces/sethington/steadystate
- Código: https://github.com/ListeningPost/steadystate
- `braindecode/cbramod-pretrained`: https://huggingface.co/braindecode/cbramod-pretrained
- `braindecode/labram-pretrained`: https://huggingface.co/braindecode/labram-pretrained
- `facebook/universal-brain-base`: https://huggingface.co/facebook/universal-brain-base
- OpenNeuro `ds004504`: doi:10.18112/openneuro.ds004504
- OpenNeuro `ds003775`: doi:10.18112/openneuro.ds003775
