# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob` es un modelo de lenguaje de investigación publicado por el usuario dimitarpg13 dentro del proyecto semsimula (Semantic Simulation). No es un transformer: se define como un modelo de lenguaje conservativo basado en un potencial escalar, con mecánica lagrangiana y un núcleo energético (energy-based) de inspiración física. Esta variante concreta corresponde a la generación 3 del estudio escalonado ("ladder") sobre OpenWebText y entrena el componente conservativo como un flujo de gradiente de primer orden verdadero, sin velocidad ni inercia, con dos pozos de modo Poisson (PM2-PMX16) y geometría riemanniana basada en métrica de Jacobi.

El modelo tiene dimensión de representación d384, se entrena exclusivamente con texto en inglés y forma parte de un experimento pre-registrado de ablación de mecanismos que compara dinámicas de primer y segundo orden con presupuesto de tokens emparejado. Su relevancia actual es metodológica: demuestra que, en esta familia, la dinámica de segundo orden solo aporta ventajas claras cuando no hay pozos; con dos pozos, el modelo de primer orden iguala o supera a su gemelo de segundo orden.

La ficha se apoya íntegramente en la model card del autor. No se dispone de número de parámetros, longitud de contexto de generación ni resultados de benchmarks estándar más allá de la perplejidad declarada en la validación de OpenWebText.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; modelo de lenguaje conservativo con potencial escalar, mecánica lagrangiana/energética, flujo de gradiente de primer orden, pozos de modo Poisson (PM2-PMX16), integración tipo BAOAB con live gradients |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos PyTorch (librería pytorch); tamaño del repositorio 0,3 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia semsimula, etiquetada como "conservative language model": un sistema basado en un potencial escalar y en dinámica lagrangiana, con un núcleo energético (energy-based) y reglas de evolución de primer orden, en lugar de bloques de atención o transformer. En esta instancia se emplean pozos de modo Poisson (PM2-PMX16), geometría riemanniana con geodesias y métrica de Jacobi, dinámica de Fock ("fock-space"), y un esquema de integración disipativa tipo BAOAB con gradientes en vivo. La variante `-fob` indica "first order, variant b": la dinámica de primer orden verdadera, sin velocidad, que sustituye al flujo de segundo orden de su gemelo.

El entrenamiento se realizó sobre Skylion007/openwebtext con exactamente 532 480 000 tokens (32 500 pasos × 32 × 512), siguiendo el presupuesto y el calendario de la escalera Gen 3, con semilla 0 y un diseño pre-registrado. Los modelos emparejados ven los mismos lotes de entrenamiento y evaluación, lo que permite comparaciones emparejadas por paso (correlación de cambios de evaluación de 0,999). No se reporta en la model card información sobre RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Generación de texto en inglés, tarea declarada de pipeline (`text-generation`).
- Entrenamiento con presupuesto de tokens emparejado y estudio de ablación de mecanismos (primer vs segundo orden; puntos de pozo K=0, 2, 16, 64).
- Modelado como sistema dinámico conservativo con potencial escalar y geometría riemanniana.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- No se declara soporte multilingüe más allá del inglés.

## Casos de uso

- Investigación en arquitecturas no transformer: permite comparar flujos de primer orden frente a segundo orden con presupuesto de tokens emparejado y lotes idénticos, lo que resulta adecuado para estudios de ablación reproducibles.
- Estudio de modelos energéticos y conservativos: aplicar un potencial escalar con dos pozos de modo Poisson para analizar estabilidad y modos de generación en un entorno controlado.
- Reproducción experimental: las semillas, el calendario y el conjunto de datos son conocidos (OpenWebText, 532,48 M tokens, 32 500 pasos), lo que facilita replicar resultados en investigación académica.
- Benchmarking metodológico: usar la perplejidad de validación (53,81) para contrastar hipótesis sobre el valor de la inercia en la dinámica del modelo.
- Docencia y formación: el modelo sirve como ejemplo práctico de sistemas de lengua con núcleo físico y métrica riemanniana en cursos de aprendizaje automático avanzado.
- Exploración de generación de texto con modelos de investigación: apto para experimentos de generación en inglés dentro de un laboratorio, dado su tamaño reducido de repositorio (0,3 GB).

## Benchmarks y rendimiento

Datos declarados en el model-index del autor (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validación) | Perplejidad (bloque 512, estabilizada; media de las últimas tres evaluaciones de 500 pasos) | 53,81 |

Comparativas internas del estudio (misma familia, presupuesto emparejado):

| Par | Corpus, tokens | Segundo orden | Primer orden | Primer orden vs segundo |
|---|---:|---:|---:|---:|
| OpenWebText | 532,5 M | 58,32 | 61,16 | +4,9 % |
| OpenWebText, 64 pozos | 532,5 M | 54,63 | 54,02 | −1,1 % |
| OpenWebText, 16 pozos | 532,5 M | 54,24 | 53,73 | −0,9 % |
| OpenWebText, 2 pozos (este modelo) | 532,5 M | 54,71 | 53,81 | −1,6 % |

Nota adicional: mejor perplejidad observada de 51,90 en el paso 31 000; evaluaciones de cierre 53,77, 53,90 y 53,76.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se reporta el número de parámetros; el repositorio ocupa 0,3 GB, lo que sugiere un modelo pequeño).
- GPU recomendadas: no especificadas por el autor.
- Cabe en GPU de consumo: no confirmado; por el tamaño del repositorio es plausible en tarjetas de gama media/alta, pero no está documentado.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la librería declarada es PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Perplejidad OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Este modelo (FO-b-PM2-PMX16) | Flujo de gradiente de primer orden, 2 pozos | 53,81 | CC-BY-4.0 | Hugging Face |
| Gemini de segundo orden PM2-PMX16 | Segundo orden, 2 pozos | 54,71 | CC-BY-4.0 | Hugging Face |
| FO-b-PMX-K16 | Flujo de primer orden, 16 pozos | 53,73 | CC-BY-4.0 | Hugging Face |
| PMX-K16 (segundo orden) | Segundo orden, 16 pozos | 54,24 | CC-BY-4.0 | Hugging Face |

No se conocen modelos comparables fuera de la propia familia semsimula; los competidores están limitados a las variantes emparejadas del estudio.

## Limitaciones y advertencias

- Es un modelo de investigación: no está orientado a producción ni con validación de calidad de generación.
- Solo soporta inglés; no se documenta capacidad multilingüe.
- Los resultados de perplejidad están declarados como no verificados por un tercero.
- No se reportan número de parámetros ni longitud de contexto, lo que dificulta planificar despliegues.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; procede tratarlos como no mitigados.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se incluyen garantías ni salvaguardas.
- La arquitectura no es transformer: muchas herramientas estándar (vLLM, TGI) probablemente no lo soportan sin adaptación específica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Colección "first vs second order": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección "Gen 3": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio del paper (incluye `First_vs_Second_Order_Series.md`): https://github.com/dimitarpg13/semsimula-paper
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
