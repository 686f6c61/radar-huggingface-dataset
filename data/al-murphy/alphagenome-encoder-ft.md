# Al-Murphy/alphagenome-encoder-ft

## Resumen

AlphaGenome Encoder fine-tuned MPRA es un conjunto de checkpoints derivados del codificador del modelo AlphaGenome de Google DeepMind, ajustados especificamente para tareas de ensayos de reportero masivamente paralelos (MPRA) y STARR-seq. El repositorio, publicado por Al-Murphy, no utiliza el transformer completo de AlphaGenome: en su lugar entrena una cabeza de regresion sobre la salida cruda del codificador a resolucion de 128 pb, lo que resulta mas economico y, en secuencias cortas de reportero, mas preciso que emplear el modelo completo.

El paquete incluye checkpoints para cuatro familias de benchmarks: lentiMPRA de Agarwal et al. (K562, HepG2, WTC11), lentiMPRA de Gosai et al. (K562, HepG2, SKNSH), STARR-seq de Drosophila (DeepSTARR) y STARR-seq de plantas (Jores et al. 2021 y Jores et al. 2026). Se distribuyen versiones en JAX (Haiku) y PyTorch, con dos etapas de ajuste: stage1 con codificador congelado (solo se entrena la cabeza) y stage2 con codificador ajustado.

Su relevancia radica en que ofrece un pipeline reproducible para predecir actividad regulatoria de secuencias de ADN a partir de constructos de reportero, con metricas de correlacion de Pearson reportadas y verificadas, y una libreria especifica (`alphagenome-ft-mpra`) que facilita la carga y la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador AlphaGenome (transformer) con cabeza de regresion MPRA; el transformer completo se omite en inferencia |
| Parametros totales | No disponible (depende del checkpoint; el repo ocupa 14,3 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; entradas son constructos de reportero (p. ej. elemento de 230 pb + cola constante de 51 pb en lentiMPRA) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de genomica; no procesa lenguaje natural) |
| Licencia | `other` / `alphagenome` (AlphaGenome Model Terms de Google DeepMind, uso no comercial) |
| Formato de pesos | Checkpoints JAX (Haiku) y PyTorch, con `config.json` por checkpoint |

## Arquitectura y entrenamiento

El modelo parte del codificador de AlphaGenome, un transformer entrenado por Google DeepMind para genomica regulatoria. En lugar de usar el transformer completo, estos checkpoints congelan o ajustan el codificador y anaden una cabeza de regresion MPRA que opera sobre la salida del codificador a resolucion de 128 pb. El entrenamiento se divide en dos etapas: stage1, donde solo se entrena la cabeza con el codificador congelado (en plantas se usa una sonda ridge, no un modelo con pesos del codificador), y stage2, donde se ajusta tambien el codificador.

Los datos de entrenamiento corresponden a los conjuntos publicos de cada benchmark: lentiMPRA de Agarwal et al. y de Gosai et al., DeepSTARR en Drosophila y STARR-seq de plantas de Jores et al. (2021 y 2026). No se dispone de informacion sobre el numero de tokens, composicion detallada del dataset ni sobre el uso de RLHF o DPO, que no aplican a este tipo de modelo. Como innovacion tecnica, destacar que la cabeza de regresion se construye dinamicamente a partir del `config.json` de cada checkpoint (con anchos variables, p. ej. 4096, 2048 o 1024 en plantas) y que el checkpoint `jores_multicondition` emplea `MPRAHead(num_outputs=5)` con columnas `[cold, dark, light, warm, maize]`.

## Capacidades

- Prediccion de actividad regulatoria de secuencias de ADN en ensayos MPRA y STARR-seq.
- Regresion sobre constructos de reportero (elemento + cola constante, adaptadores de libreria o 35S enhancer + promotor minimo + 5' UTR + codigo de barras).
- Evaluacion de efectos de variantes de un solo nucleotido (SNV) en paneles de Gosai et al.
- Prediccion multi-condicion (5 condiciones en `jores_multicondition`: frio, oscuridad, luz, calor y maiz).
- Soporte de dos backends: JAX (Haiku) y PyTorch, segun disponibilidad por benchmark.
- Carga programatica mediante `list_pretrained()` y `load_pretrained()` de la libreria `alphagenome-ft-mpra`.
- No soporta generacion de texto, codigo, vision, tool calling ni agentes; no es un modelo de lenguaje.

## Casos de uso

- Priorizacion de variantes regulatorias: usar los checkpoints de Gosai et al. para puntuar efectos de SNV (Ref-Alt) en K562, HepG2 y SKNSH y priorizar candidatos en estudios de asociacion.
- Diseno de librerias de reportero: predecir la actividad de constructos lentiMPRA (elemento de 230 pb + cola de 51 pb) antes de sintetizar la libreria, reduciendo costes experimentales.
- Analisis de enhancers en plantas: emplear los checkpoints de Jores et al. (leaf/proto, modos combined, enhancer y promoter_only) para clasificar elementos regulatorios en tabaco y maiz.
- Estudios de desarrollo en Drosophila: usar DeepSTARR para distinguir enhancers de desarrollo y de mantenimiento (housekeeping) en secuencias cortas.
- Evaluacion de condiciones ambientales: con `jores_multicondition`, predecir la respuesta de un mismo constructo en cinco condiciones (frio, oscuridad, luz, calor, maiz) y comparar perfiles.
- Integracion en pipelines bioinformaticos: cargar checkpoints via `load_pretrained` en scripts de Python para puntuar lotes de secuencias y alimentar analisis posteriores (p. ej. modelos de expresion o cribados).
- Validacion de modelos genomicos: usar las metricas de Pearson reportadas como referencia reproducible al comparar nuevas aproximaciones de prediccion regulatoria.

## Benchmarks y rendimiento

Correlacion de Pearson en test para checkpoints PyTorch:

| Checkpoint | Tarea | Congelado (stage1) | Ajustado (stage2) |
|---|---|---|---|
| `mpra_K562` | lentiMPRA K562 | 0,8528 | 0,8806 |
| `mpra_HepG2` | lentiMPRA HepG2 | 0,8681 | 0,8880 |
| `mpra_WTC11` | lentiMPRA WTC11 | 0,8324 | 0,8411 |
| `starrseq_drosophila` | DeepSTARR (dev + hk) | 0,6184 | 0,7468 |
| `jores_multicondition` | Jores 2026 plant MPRA (5 cond.) | — | 0,841 |

Drosophila es la media de dos tareas (ajustado: dev 0,7193; hk 0,7744). `jores_multicondition` es la media de 5 condiciones (cold 0,822; dark 0,887; light 0,873; warm 0,853; maize 0,770).

Checkpoints JAX para STARR-seq de plantas (Jores 2021), Pearson en test:

| Tejido | Modo | Sonda (stage1) | Ajustado (stage2) |
|---|---|---|---|
| leaf | combined | 0,7821 | 0,8899 |
| leaf | enhancer | 0,7660 | 0,8749 |
| leaf | promoter_only | 0,6876 | 0,7802 |
| proto | combined | 0,7884 | 0,8795 |
| proto | enhancer | 0,6870 | 0,8036 |
| proto | promoter_only | 0,7015 | 0,7683 |

Checkpoints JAX para lentiMPRA de Agarwal et al. (`mpra-<celula>-optimal`), Pearson en test:

| Checkpoint | Tarea | Sonda (stage1) | Ajustado (stage2) |
|---|---|---|---|
| `mpra-HepG2-optimal` | lentiMPRA HepG2 | 0,8643 | 0,8885 |
| `mpra-K562-optimal` | lentiMPRA K562 | 0,8555 | 0,8801 |
| `mpra-WTC11-optimal` | lentiMPRA WTC11 | 0,8299 | 0,8403 |

Checkpoints JAX para lentiMPRA de Gosai et al. (Pearson medio por celula, figura de 4 paneles del paper):

| Panel | Sonda (S1) | Ajustado (S2) |
|---|---|---|
| Genomic Reference | 0,877 | 0,910 |
| High-Activity Designed | 0,709 | 0,776 |
| SNV Effects (Ref-Alt) | 0,364 | 0,400 |

Reproducido en el repositorio: cargando `Gosai-K562-optimal/stage2` y puntuando el conjunto K562 held-out chr7+13 se obtiene Pearson 0,9195.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 14,3 GB, por lo que se requiere espacio en disco equivalente y VRAM acorde al checkpoint cargado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria `alphagenome-ft-mpra` (JAX/Haiku o PyTorch); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Requisito adicional: es necesario aceptar los terminos de `google/alphagenome-all-folds` (acceso restringido) y ejecutar `huggingface-cli login` antes de cargar los pesos base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlphaGenome Encoder FT MPRA | No disponible | No disponible | Pearson hasta 0,9195 (K562, Gosai) | AlphaGenome Model Terms (no comercial) | Hugging Face + GitHub |
| AlphaGenome (base, DeepMind) | No disponible | No disponible | No disponible en esta ficha | AlphaGenome Model Terms | Acceso restringido |
| Otros modelos de prediccion MPRA | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos son derivados de AlphaGenome y estan sujetos a los AlphaGenome Model Terms de Google DeepMind, con restriccion de uso no comercial. Solo el codigo de ajuste es Apache-2.0.
- Requiere acceso restringido a los pesos base `google/alphagenome-all-folds`, lo que anade un paso de autenticacion y aceptacion de terminos.
- Las entradas deben ser constructos de reportero especificos de cada checkpoint (elemento + cola, adaptadores o 35S enhancer + promotor + 5' UTR + codigo de barras); no son secuencias genomicas desnudas.
- En lentiMPRA existen dos colas no intercambiables y los checkpoints JAX y PyTorch usan actualmente colas distintas; la cola original tenia un error de orientacion (promotor minimo invertido) que se corrigio en los checkpoints `-optimal` (reentrenados el 2026-11-24).
- Los `stage1` de plantas son sondas ridge sin pesos del codificador; deben cargarse con `load_plant_probe()`.
- El ancho de la cabeza en plantas varia por celula (4096, 2048, 1024) y se registra en `config.json`; no debe asumirse un valor por defecto.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero las predicciones son estimaciones estadisticas que requieren validacion experimental.
- No hay informacion sobre sesgos, cobertura de idiomas ni limitaciones de contexto mas alla de las entradas de constructo.
- Uso en produccion: al tratarse de un modelo de investigacion con licencia no comercial y acceso restringido, no es adecuado para productos comerciales sin autorizacion expresa.

## Enlaces

- Hugging Face: https://huggingface.co/Al-Murphy/alphagenome-encoder-ft
- Repositorio de codigo: https://github.com/Al-Murphy/alphagenome_FT_MPRA
- Documentacion de pesos: https://github.com/Al-Murphy/alphagenome_FT_MPRA/blob/main/docs/model_weights.md
- Pesos base AlphaGenome: https://huggingface.co/google/alphagenome-all-folds
- Terminos del modelo AlphaGenome: https://deepmind.google.com/science/alphagenome/model-terms
