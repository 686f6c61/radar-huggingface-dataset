# AfterlightHDHR/maigen

## Resumen

maigen es un generador automático de tablaturas (charts) para el juego de ritmo maimai, desarrollado por el usuario AfterlightHDHR. Se construye sobre un ajuste fino del modelo Mapperatorinator v32-mini, un transformer encoder-decoder de 55,8 millones de parámetros originalmente entrenado para generar beatmaps de osu!, adaptado aquí para emitir archivos `maidata.txt` en formato simai. Recibe como entrada audio (log-mel a 16 kHz) junto con nivel y dificultad, y opcionalmente un mapa de osu! de la misma canción para obtener la rejilla de timing.

El modelo es relevante como ejemplo de transferencia de dominio entre juegos de ritmo: reutiliza el vocabulario y la arquitectura preentrenada de Mapperatorinator y añade tokens específicos de maimai (tipos de nota, botones, zonas táctiles, formas de slide, duraciones, esperas y condiciones de nivel/dificultad/DX-STD) al embedding del decodificador y a la cabeza de salida. El entrenamiento se realizó en una única GPU RTX 3050 de portátil, lo que condiciona tanto el alcance como la calidad del resultado.

El proyecto se distribuye con una licencia propia (`maigen-openrail-m`) que restringe la publicación de los charts generados, y el propio autor advierte de que la calidad es propia de un creador novato: los charts son jugables pero no competitivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (base Mapperatorinator v32-mini) |
| Parametros totales | 55,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio a secuencia, no multilingüe) |
| Licencia | maigen-openrail-m (licencia propia basada en OpenRAIL) |
| Formato de pesos | PyTorch (`model.pt`) y vocabulario `new.json` |

## Arquitectura y entrenamiento

maigen hereda la arquitectura de Mapperatorinator v32-mini: un transformer encoder-decoder de 55,8 M de parámetros que procesa audio de entrada como log-mel a 16 kHz y genera secuencias de tokens. El vocabulario preentrenado se conserva íntegro y se amplía con tokens de maimai en el embedding del decodificador y en la cabeza de salida: tipos de nota, botones, zonas táctiles, formas de slide, duraciones, esperas y condiciones de nivel, dificultad y modo DX/STD.

El proceso de ajuste fino se realizó en dos fases: primero un linear probe con el encoder congelado para que los tokens nuevos aprendieran, y después el desbloqueo del decodificador. Se aplicó `torch.compile` al decodificador. Todo el entrenamiento se llevó a cabo en una única GPU RTX 3050 de portátil. La generación emplea un muestreo en dos pasadas: cadenas de borrador que planifican la densidad por ventana y una pasada final que sigue ese plan, con filtros de jugabilidad que impiden momentos con tres o más manos simultáneas y notas en el instante de liberación de un hold.

## Capacidades

- Generación de charts de maimai en formato `maidata.txt` (simai) a partir de audio.
- Condicionamiento por nivel (por ejemplo, 14.7 para 14+) y dificultad (slot simai de 2 a 6: Basic a Re:Master).
- Condicionamiento por modo DX o STD.
- Uso opcional de un mapa de osu! (`.osu`) de la misma canción para obtener la rejilla de timing; sin él, el modelo estima el BPM por su cuenta.
- Muestreo en dos pasadas con planificación de densidad y filtros de jugabilidad.
- Parámetros de generación ajustables: temperatura, top_p, temperatura de posición, refuerzo de toques, multiplicador de slides, número de cadenas de borrador y finales, alineación de rejilla, bonus de repetición de patrones y guiado por audio (CFG).
- No soporta tool calling, agentes, visión, audio de salida ni capacidades multilingües en el sentido habitual.

## Casos de uso

- Generación de charts para simuladores de maimai (MajdataPlay, AstroDX): el modelo produce un `maidata.txt` directamente cargable en estos simuladores a partir de un archivo de audio y un nivel objetivo, lo que permite disponer de contenido jugable para canciones sin chart oficial.
- Prototipado rápido de dificultades: dado un audio y un nivel, se pueden generar variantes en distintos slots (Basic a Re:Master) para comparar densidades y patrones antes de un trabajo manual.
- Asistencia a creadores de charts: el chart generado sirve como borrador inicial sobre el que un creador humano puede iterar, aprovechando la planificación de densidad por ventanas del muestreo en dos pasadas.
- Investigación en generación de contenido para juegos de ritmo: el modelo es un caso reproducible de transferencia de dominio desde osu! (Mapperatorinator) a maimai mediante ampliación de vocabulario y ajuste fino en dos fases.
- Experimentación con condicionamiento por timing externo: el uso de un `.osu` como fuente de rejilla permite estudiar cómo afecta la alineación temporal a la calidad del chart generado, con parámetros como `osu_plan` y `align`.
- Evaluación comparativa con charts reales: el repositorio incluye `tools/score.py` para puntuar charts generados frente a Masters reales de un conjunto de validación, útil para medir mejoras de configuración.
- Docencia y proyectos de curso: el propio autor indica que el modelo se creó como proyecto de asignatura, y el flujo de entrenamiento (`build`, `train`, `eval`) está documentado para reproducir el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye una herramienta de evaluación (`tools/score.py`) que compara charts generados con Masters reales de un conjunto de validación, pero no se proporcionan cifras en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 55,8 M de parámetros el modelo es muy pequeño y debería caber holgadamente en cualquier GPU consumer, pero no se da una cifra concreta.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una RTX 3050 de portátil, lo que sugiere que la inferencia es viable en GPUs consumer de gama baja.
- Cabe en GPU consumer: sí, según el hardware de entrenamiento indicado (RTX 3050 de portátil), aunque no se especifica el consumo exacto de VRAM.
- Opciones de despliegue: el flujo documentado es Python con PyTorch y torchaudio, importando el código `osuT5` de Mapperatorinator. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maigen | 55,8 M | no disponible | Generación de charts de maimai | maigen-openrail-m | Hugging Face |
| Mapperatorinator v32-mini | 55,8 M (modelo base) | no disponible | Generación de beatmaps de osu! | no disponible en la información | GitHub (OliBomby) |
| Mapperatorinator (versiones mayores) | no disponible | no disponible | Generación de beatmaps de osu! | no disponible en la información | GitHub (OliBomby) |

No se dispone de datos de benchmarks ni de otros generadores de charts de maimai en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Calidad limitada: el autor describe el resultado como propio de un creador novato, con niveles que se sienten aproximadamente 0,5 por debajo del solicitado, pocos slides lentos, escasos giros y buildups mejorables.
- Entrenamiento restringido: el ajuste fino se hizo en una única RTX 3050 de portátil, lo que limita el volumen y la diversidad de datos de entrenamiento.
- Los datos de entrenamiento no se incluyen en el repositorio.
- Riesgo de alucinación en el sentido de patrones de notas poco musicales o mal alineados con el audio, especialmente sin un `.osu` que aporte la rejilla de timing.
- Restricciones de licencia: los charts generados llevan la etiqueta `&des=maigen (AI generated, not for public upload)` que no debe eliminarse; la licencia prohíbe subir los charts a Majdata, a paquetes de charts o presentarlos como hechos a mano. Se permite jugarlos en privado y mostrarlos manteniendo la etiqueta "(maigen)" en el título.
- El modelo se distribuye "tal cual", sin garantía; el usuario asume la responsabilidad por lo generado y la indemnización recogida en la sección 13 de la licencia.
- Los charts no son compatibles con el arcade real de maimai, solo con simuladores (MajdataPlay, AstroDX).
- No está afiliado ni respaldado por SEGA; maimai y sus charts oficiales pertenecen a SEGA.
- No se especifican sesgos, limitaciones de idioma ni longitud de contexto en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AfterlightHDHR/maigen
- Repositorio de código: https://github.com/Afterlight0338/maigen
- Licencia del modelo: https://huggingface.co/AfterlightHDHR/maigen/blob/main/LICENSE
- Licencia del código: https://github.com/Afterlight0338/maigen/blob/main/LICENSE
- Modelo base Mapperatorinator: https://github.com/OliBomby/Mapperatorinator
