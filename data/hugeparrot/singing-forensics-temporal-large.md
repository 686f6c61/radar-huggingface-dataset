# hugeparrot/singing-forensics-temporal-large

## Resumen

`hugeparrot/singing-forensics-temporal-large` es un paquete de componentes aprendidos y recetas de decodificacion para un sistema de investigacion denominado E20-BC large temporal, orientado a analisis forense de canto (singing forensics). Lo publica el usuario `hugeparrot` en Hugging Face y no es un modelo generativo de texto ni un encoder de audio autonomo: requiere pares alineados de audio editado y referencia de identidad, junto con un contrato historico de caracteristicas privilegiadas.

El paquete ocupa 6,0 GB en el repositorio y se distribuye en formato `joblib`, con componentes finales de un ensemble y seis recetas de decodificacion congeladas por pliegue externo (outer-fold). El autor declara explicitamente que no es un modelo audio-only ni una version lista para produccion, sino una cota superior de investigacion con entradas privilegiadas.

Su relevancia es acotada: sirve como referencia metodologica para tareas de deteccion de ediciones, pitch y drift en canto, pero sus metricas no son comparables con las de modelos compactos audio-only porque las condiciones de entrada difieren.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (ensemble de cabezales y bosques aprendidos con decodificadores OOF por grupo de fuente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `joblib`, no cuantizables como LLM) |
| Idiomas soportados | no disponible (tarea de audio) |
| Licencia | research-use-and-upstream-terms (licencia `other` con terminos de terceros) |
| Formato de pesos | joblib |
| Tamano del repositorio | 6,0 GB |
| Pipeline | no disponible |
| Fecha de creacion | 2026-12-04 |
| Ultima actualizacion | 2026-12-04 |

## Arquitectura y entrenamiento

El sistema se describe como un ensemble final de componentes aprendidos (cabezales y bosques) combinados con seis recetas de decodificacion congeladas por pliegue externo, mas decodificadores OOF de pitch y drift agrupados por fuente. El autor indica que solo se incluyen los componentes de dependencia finales: aquellos seleccionados en el ensemble final permanecen necesarios aunque fueran mas debiles de forma aislada. No se publican pesos alternativos rechazados, checkpoints intermedios, optimizador, caches de caracteristicas o predicciones, informes por ejemplo, candidatos P8, audio, logs ni borradores.

El entrenamiento no se detalla en la model card: no hay numero de tokens, composicion del dataset, ni indicacion de RLHF/DPO (no aplica a este tipo de sistema). La innovacion metodologica destacable es el uso de un contrato de caracteristicas privilegiadas derivadas de pares alineados editado/referencia, y la validacion mediante un chequeo de reproduccion de pesos finales (`EVALUATION_REPRODUCTION.json`) antes de publicar la particion de evaluacion asociada. Las cabezas y bosques finales se recalcularon desde representaciones derivadas de audio crudo fijas, pero la cadena completa del encoder de audio preentrenado no se volvio a ejecutar.

## Capacidades

- Analisis forense de canto sobre pares alineados de audio editado y referencia de identidad.
- Deteccion a nivel de frame y de evento (event mAP) de ediciones, pitch y drift.
- Decodificacion con seis recetas congeladas por pliegue externo.
- Decodificadores OOF de pitch y drift agrupados por fuente.
- No soporta tool calling ni function calling (no es un LLM).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (tarea de audio).
- No es un modelo audio-only: exige entradas privilegiadas alineadas.

## Casos de uso

- Investigacion en forensia de canto: usar el paquete como cota superior de referencia para medir cuanto se acerca un modelo audio-only compacto a un sistema con entradas privilegiadas.
- Reproduccion de resultados academicos: el chequeo de reproduccion de pesos finales y el archivo `EVALUATION_REPRODUCTION.json` permiten verificar metricas exactas y tolerancias sobre la particion publicada.
- Analisis de ediciones en grabaciones vocales: con pares editado/referencia alineados, el sistema detecta ediciones a nivel de frame y de evento.
- Estudio de pitch y drift: los decodificadores OOF especificos permiten analizar desviaciones de afinacion y deriva en interpretaciones cantadas.
- Desarrollo de baselines: sirve como referencia para disenar modelos compactos que operen solo con audio y comparar la brecha de rendimiento.
- Validacion metodologica: el contrato de caracteristicas privilegiadas y la separacion por grupos de fuente son utiles como plantilla para evitar fugas de datos en evaluaciones.

## Benchmarks y rendimiento

Metricas declaradas por el autor sobre desarrollo abierto (combinando resultados congelados de frame/nueve clases y decodificadores OOF de pitch/drift por grupo de fuente):

| Metrica | Valor |
|---|---|
| Composite fine11 frame PR-AUC | 0,9342462118 |
| Composite fine11 event mAP | 0,6327092840 |
| Pitch frame | 0,894382009 |
| Pitch event | 0,507903627 |
| Drift frame | 0,870348719 |
| Drift event | 0,413044654 |

El autor advierte que estas cifras no corresponden a un unico encoder desplegable sobre un conjunto de test nuevo y que no deben compararse con las de un modelo compacto audio-only como si las condiciones de entrada fueran identicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 6,0 GB en `joblib`, pero no se especifica el consumo en ejecucion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no es un modelo para vLLM, llama.cpp, Ollama ni TGI. El codigo de reconstruccion esta en un repositorio privado de GitHub con acceso restringido al propietario.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica modelos comparables y el propio autor advierte que las metricas privilegiadas no son comparables con las de modelos audio-only compactos. No se dispone de datos de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo audio-only: requiere pares alineados de audio editado y referencia de identidad con el contrato historico de caracteristicas privilegiadas.
- No es una version lista para produccion; el autor lo declara explicitamente como sistema de investigacion.
- Las metricas publicadas no son de un unico encoder desplegable sobre un test nuevo y no deben compararse con modelos audio-only.
- Licencia `research-use-and-upstream-terms`: restricciones para uso comercial y terminos de terceros en `Singing_Forensics/THIRD_PARTY_TERMS.md`.
- El codigo, las definiciones de caracteristicas y las instrucciones de reconstruccion estan en un repositorio privado de GitHub con acceso solo para el propietario, lo que limita la reproducibilidad externa.
- No se publican pesos alternativos rechazados, checkpoints intermedios, caches ni informes por ejemplo, lo que dificulta auditorias independientes.
- La cadena completa del encoder de audio preentrenado no se volvio a ejecutar en la comprobacion de reproduccion.
- Riesgo de alucinacion y sesgos: no aplica en el sentido de un LLM, pero no se documentan sesgos del sistema en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hugeparrot/singing-forensics-temporal-large
- Dataset de evaluacion: https://huggingface.co/datasets/hugeparrot/singing-forensics-evaluation
- Terminos de terceros: https://huggingface.co/hugeparrot/singing-forensics-temporal-large/blob/main/Singing_Forensics/THIRD_PARTY_TERMS.md
- Repositorio de codigo (privado): https://github.com/SuperParrot/Singing_Forensics
