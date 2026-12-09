# alexeysakhalin/Virtual-Dish-3D

## Resumen

Virtual Dish 3D v0.31.1 (nombre interno `Tumor-4350`) es un gemelo digital neuro-mecanicista del microentorno tumoral humano, desarrollado por Alexey Petukhov (usuario de Hugging Face `alexeysakhalin`). No es un modelo de lenguaje: es un simulador biologico hibrido que combina un surrogate neuronal de bioquimica, un modelo estequiometrico de ensamblaje proteico y una red regulatoria genetica, todo ello verificado formalmente en Lean 4. Modela 18 tipos celulares interactuantes, 5.941 dianas de knockout CRISPR virtuales, 48 farmacos oncologicos de molecula pequena, terapias CD8+ TCR y CAR-T, y 25 campos de ecuaciones en derivadas parciales de reaccion-difusion en 3D.

El nucleo `Tumor-4350` integra 9.101 coordenadas intracelulares acopladas por celula tumoral viva, distribuidas en tres capas: un surrogate bioquimico con 353 estados y 62 leyes de conservacion exactas (R² entre 0,99974 y 0,99997), un ensamblaje macromolecular con 32 maquinas proteicas y 16 pools maduros, y una red regulatoria dispersa de 4.350 genes (8.700 transcritos mRNA + proteina) con 27.616 aristas con signo. Esta ultima se enriquece mediante destilacion zero-shot desde `google/cellgemma-e4b` sobre 2.662 prompts de perturbacion, filtrados por priors fisicos de interaccion proteina-proteina y TF-diana.

El modelo es relevante porque propone una alternativa hibrida a los foundation models de perturbacion transcriptomica puros (como CellGemma-E4B) y a los modelos ODE clasicos de 50-250 variables: combina la cobertura de priors transcriptomicos de un LLM biologico con la exigencia fisica de las leyes de conservacion y la estequiometria 1:1 de complejos proteicos. El repositorio pesa 0,4 GB, contiene 43.399.583 parametros en safetensors FP32 y se distribuye con licencia MIT para codigo y pruebas formales, y CC BY 4.0 para pesos y shards de la campana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido neuro-mecanicista (surrogate neuronal bioquimico + modelo estequiometrico + red regulatoria sparse-CSR) con verificacion formal en Lean 4.36.0 |
| Parametros totales | 43.399.583 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; opera sobre 9.101 coordenadas intracelulares por celula y 25 campos PDE 3D) |
| Tipos de cuantizacion | no disponible; pesos publicados en FP32 (SafeTensors) |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | MIT para codigo y pruebas formales; CC BY 4.0 para pesos, shards de campana y tablas curadas |
| Formato de pesos | SafeTensors (FP32) |

## Arquitectura y entrenamiento

La arquitectura se organiza en tres capas o "floors" acopladas. La Floor 1 es un surrogate neuronal bioquimico que preserva moieties, con 353 estados y 62 leyes de conservacion exactas, y un ajuste R² de 0,99974 a 0,99997 frente a la simulacion de referencia. La Floor 2 implementa ensamblaje estequiometrico exacto de proteinas con 32 maquinas proteicas (M01..M32) y 16 pools maduros. La Floor 3 es una red regulatoria sparse-CSR de 4.350 genes (8.700 transcritos mRNA y proteina) con 27.616 aristas con signo, disenada para ser formalmente contractiva y verificada en Lean 4.36.0 con 0 `sorry` y 0 axiomas personalizados.

El entrenamiento combina destilacion zero-shot desde `google/cellgemma-e4b` sobre 2.662 prompts de perturbacion (2.662/2.662 procesados) con filtrado mediante priors fisicos de interaccion proteina-proteina y TF-diana. La evaluacion se realiza sobre el split held-out de `Frangieh et al., Nature Genetics 2021` (85 knockouts CRISPR, melanoma humano, Perturb-CITE-seq con condiciones Control, IFN-γ y co-cultivo con TIL), pre-registrado con un manifiesto SHA-256 y ejecutado en una unica pasada sin reajuste. El autor audita explicitamente los 10 datasets del corpus de entrenamiento de CellGemma-E4B y confirma 0 solapamiento con Frangieh 2021.

## Capacidades

- Simulacion 3D de microentorno tumoral con 18 tipos celulares interactuantes y 25 campos de reaccion-difusion (PDE) acoplados.
- Knockout CRISPR virtual sobre 5.941 dianas genicas con propagacion de efectos a traves de la red regulatoria.
- Simulacion farmacologica de 48 moleculas pequenas oncologicas.
- Modelado de terapias celulares: CD8+ TCR y CAR-T con dominios de senalizacion CD28z y 4-1BBz.
- Prediccion de cascadas transcriptomicas (RNA) y de proteinas de superficie via CITE-seq ADT.
- Condicionamiento por citocinas (p. ej. IFN-γ) y por co-cultivo con linfocitos infiltrantes de tumor (TIL).
- Reproduccion de perfiles de perturbacion multi-cancer mediante destilacion desde CellGemma-E4B.
- Verificacion formal de propiedades del modelo (contractividad, conservacion) en Lean 4.36.0.
- Visualizacion interactiva mediante un reproductor WebGL2 de microscopia multifoton confocal 3D.
- Campana abierta de 169.142 escenas 3D organizadas en 2.649 shards.

## Casos de uso

- Descubrimiento de dianas oncologicas: el modelo permite ejecutar knockouts CRISPR virtuales sobre las 5.941 dianas y observar la cascada transcriptomica y proteica resultante, filtrando candidatos antes de validacion experimental.
- Reposicionamiento de farmacos: simular los 48 farmacos oncologicos sobre el gemelo digital y comparar respuestas entre los 18 tipos celulares del microentorno, incluyendo celulas inmunes infiltradas.
- Diseno y evaluacion de terapias CAR-T: modelar la senalizacion CD28z y 4-1BBz en el contexto del microentorno 3D y predecir la activacion de la sinapsis citotoxica CD8+.
- Estudio de resistencia a inmunoterapia: condicionar la simulacion con IFN-γ y co-cultivo con TIL para reproducir estados de agotamiento o evasion inmunitaria en melanoma y otros tumores.
- Validacion de hipotesis mecanisticas: usar la red regulatoria de 27.616 aristas con signo para comprobar si una via propuesta es consistente con las leyes de conservacion y la estequiometria proteica.
- Docencia y divulgacion en oncologia computacional: el reproductor WebGL2 permite explorar visualmente escenas 3D de sinapsis inmunitarias y celulas dendriticas estrelladas, util en cursos y seminarios.
- Generacion de datasets sinteticos pre-experimentales: la campana de 169.142 escenas puede emplearse para priorizar experimentos de Perturb-seq o CITE-seq reales antes de incurrir en costes de laboratorio.

## Benchmarks y rendimiento

Evaluacion controlada sobre el split held-out de `Frangieh et al., Nature Genetics 2021` (85 knockouts, misma particion y mismos pares de genes para todos los regimenes):

| Regimen evaluado | Condicionamiento | Hubs ciegos con signo % (n=993/534) | Aristas distales nuevas con signo % (n=39) | Cascada RNA Pearson r (Spearman ρ) | Proteina de superficie CITE-seq ADT Pearson r (Spearman ρ) |
|---|---|---|---|---|---|
| CellGemma-E4B sin condicionar (prompts solos, 21/21 hubs) | Solo rankings basales, sin IFN-γ ni TIL | 54,1 % sobre hits alcanzados (6,9 % de alcance; r = 0,01) | no disponible | no disponible (sin condicionar a IFN-γ/TIL) | no soportado (solo RNA) |
| Tumor-4350 (mecanistico) | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

El extracto de la model card disponible se interrumpe a mitad de la tabla de ablacion; los datos completos del regimen mecanistico y del hibrido no constan en la informacion proporcionada. El autor advierte explicitamente que las cifras publicadas de CellGemma-E4B (r = 0,28 ± 0,02 en TISCH; 0,16-0,45 en KOs no vistos de VCC/Jurkat/K562) no son comparables directamente por diferencias de tipos celulares, estimulos y subconjuntos de genes.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 0,4 GB y los pesos estan en FP32; la huella en GPU es del orden de 1-2 GB incluyendo overhead, aunque no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para cargar los pesos; para simulaciones 3D con los 25 campos PDE y el reproductor WebGL2 se recomienda una GPU dedicada (RTX 3060 o superior).
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna (RTX 2060, RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo (los pesos son SafeTensors), y el reproductor WebGL2 servido como Hugging Face Space. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Virtual Dish 3D v0.31.1 (Tumor-4350) | Gemelo digital neuro-mecanistico verificado | 43,4 M | 18 tipos celulares, 5.941 KOs, 25 PDE 3D | MIT (codigo) / CC BY 4.0 (pesos) | Hugging Face, 62 descargas |
| google/cellgemma-e4b | Foundation model de perturbacion transcriptomica | no disponible en la informacion | 10 datasets de perturbacion, RNA-only | no disponible en la informacion | Hugging Face (referenciado como fuente de destilacion) |
| Modelos ODE clasicos de biologia celular | Mecanisticos | 50-250 variables | Sin cobertura genomica amplia | variable | literatura |

La comparativa es estructural, no de rendimiento: el autor argumenta que los foundation models de perturbacion carecen de conservacion fisica y estequiometria, mientras que los ODE clasicos no cubren miles de genes. No se dispone de una comparacion numerica completa en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo biologico, no linguistico: no procesa texto ni responde a prompts en lenguaje natural; no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- El extracto de la model card esta incompleto: la tabla de ablacion se corta y faltan los resultados del regimen mecanistico e hibrido, por lo que no es posible verificar las afirmaciones de rendimiento del autor con los datos disponibles.
- Las cifras de CellGemma-E4B citadas corresponden a estudios cruzados con tipos celulares, estimulos y subconjuntos de genes distintos; el propio autor advierte que no son comparaciones directas.
- Solo se ha validado sobre un split held-out (Frangieh 2021, melanoma); la generalizacion a otros tumores, tejidos o especies no esta documentada.
- La verificacion formal en Lean 4.36.0 (0 `sorry`, 0 axiomas personalizados) cubre propiedades estructurales del modelo, no la validez biologica de sus predicciones.
- La destilacion desde CellGemma-E4B puede heredar sesgos del corpus de entrenamiento de este ultimo (10 datasets, predominio de lineas celulares establecidas).
- Riesgo de alucinacion biologica: las cascadas predichas pueden ser plausibles mecanicamente pero no reproducirse in vivo; se recomienda validacion experimental antes de cualquier uso traslacional.
- Uso comercial permitido bajo CC BY 4.0 para pesos (requiere atribucion) y MIT para codigo; no se imponen restricciones adicionales conocidas, pero el caracter sanitario del dominio aconseja revision legal especifica.
- El modelo no sustituye en ningun caso el criterio clinico ni la validacion experimental; no debe usarse para decisiones terapeuticas directas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexeysakhalin/Virtual-Dish-3D
- Space interactivo 3D: https://huggingface.co/spaces/alexeysakhalin/Virtual-Dish-3D
- Resumen ejecutivo cientifico (PDF, 4 paginas): `Virtual_Dish_3D_v031_Scientific_and_Validation_Summary.pdf` en el repositorio
- Version Markdown del resumen: `Virtual_Dish_3D_v031_Scientific_and_Validation_Summary.md` en el repositorio
- DOI de la release previa v0.30.1 (Zenodo): https://doi.org/10.5281/zenodo.24814597
- Modelo fuente de destilacion: https://huggingface.co/google/cellgemma-e4b
- Referencia del split de evaluacion: Frangieh et al., Nature Genetics 2021 (Perturb-CITE-seq en melanoma humano)
- Manifiesto SHA-256 del split: `26f23db7e0a8f109...` (documentado en `benchmarks/FRANGIEH_BLIND85_SINGLE_PASS_REPORT.md`)
