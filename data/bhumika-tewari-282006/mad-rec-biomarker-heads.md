# bhumika-tewari-282006/mad-rec-biomarker-heads

## Resumen

MAD-REC Biomarker Heads es una coleccion de cabezales ligeros y calibrados que se montan sobre codificadores congelados de patologia y tomografia computarizada (TC). El modelo no es una red neuronal de gran tamano, sino un conjunto de clasificadores especializados que estiman el estado de biomarcadores a partir de la morfologia de tejido teñido con H&E y de la expresion de ARN-seq de tumor bulk, ademas de verificar el diagnostico de una laminas (origen tisular, adenocarcinoma frente a carcinoma escamoso, tumor frente a normal) y estimar la sospecha de malignidad valorada por radiologos en nodulos pulmonares de TC.

El desarrollo corre a cargo de bhumika-tewari-282006 y se distribuye bajo licencia Apache-2.0, con la etiqueta explicita de uso exclusivo en investigacion. Cubre siete tipos de carcinoma (pulmon, colorrectal, pancreatico, mama, prostata, gastrico y endometrial) y emplea aprendizaje multi-instancia con atencion cerrada, ensembles de validacion cruzada de cinco modelos, escalado de temperatura y abstencion por conformal prediction. Su relevancia actual radica en que ofrece una via reproducible y calibrada para explorar biomarcadores a partir de datos publicos de TCGA y CPTAC sin reentrenar codificadores de patologia de gran tamano.

El repositorio ocupa 0,3 GB y la libreria es PyTorch. No se trata de un modelo generativo ni de un LLM: es un pipeline de clasificacion de imagenes medicas y expresion genica, por lo que las comparaciones con modelos de lenguaje no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezales sobre codificadores congelados: gated-attention MIL (ABMIL), regresion logistica L2, stacker logistico y CNN 3D pequena |
| Parametros totales | no disponible (cabezales ligeros sobre backbones congelados; el repo pesa 0,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de imagen y expresion genica, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (libreria PyTorch; no se detalla safetensors ni GGUF) |

## Arquitectura y entrenamiento

El sistema se compone de cinco bloques. Los cabezales de biomarcadores en H&E parten de embeddings de teselas de una imagen de lamina completa (0,5 um/px, 224 px) extraidos por Hibou-B (Apache-2.0, en serving) y H-optimus-0 (Apache-2.0, en investigacion), ambos congelados, y aplican atencion multi-instancia con compuerta (ABMIL), un ensemble de cinco modelos de validacion cruzada, escalado de temperatura y abstencion por split-conformal. Los cabezales de expresion usan log2(TPM+1) de genes codificantes de proteinas y una regresion logistica L2 sobre los 2000 genes mas variables, con el mismo esquema de ensemble y calibracion. La fusion de lamina, expresion y datos clinicos (edad, sexo, estadio) se realiza con un stacker logistico con indicadores explicitos de modalidad ausente y entrenamiento con modality-dropout. Los cabezales de diagnostico usan el embedding medio de teselas de una lamina con regresion logistica multinomial, ensemble de cinco modelos, escalado de temperatura y conjuntos de prediccion conformes. El modelo de nodulo en TC procesa un cubo de 64 mm alrededor del nodulo a 1 mm isotropico con HU recortado a [-1000, 400] mediante una CNN 3D pequena entrenada desde cero (aproximadamente 0,9 GMAC por recorte), con ensemble de cinco modelos y abstencion conformal.

El protocolo de entrenamiento y evaluacion es de validacion cruzada de cinco pliegues a nivel de paciente, de modo que un paciente nunca aparece simultaneamente en entrenamiento y prueba; un pliegue se reserva para early stopping, escalado de temperatura y calibracion conformal. Los intervalos son bootstrap a nivel de paciente al 95 % con 1000 remuestreos. Los cabezales de H&E se evaluan tambien en condicion de serving (muestra aleatoria de 192 teselas por lamina) y se entrena una linea base de regresion logistica con pooling medio bajo el protocolo identico. Los datos proceden de TCGA-LUAD, TCGA-COAD, TCGA-READ, TCGA-PAAD, TCGA-BRCA, TCGA-PRAD, TCGA-STAD, TCGA-UCEC y TCGA-LUSC (laminas diagnosticas de acceso abierto, con submuestreo reproducible por md5 del identificador de paciente para las cohortes de mama, endometrio y escamoso), con etiquetas derivadas de llamadas somaticas abiertas y anotacion clinica publica (cBioPortal PanCancer Atlas y estudios legacy de TCGA: estado de receptores, Gleason, grado, estado nodal, carga mutacional tumoral, subtipos moleculares consenso); ARN-seq bulk del GDC en formato STAR (TPM) para los cabezales de expresion; laminas y ARN-seq de CPTAC-3 como cohortes externas; y nodulos LIDC-IDRI con valoraciones de malignidad de radiologos. Las etiquetas de mutacion proceden de llamadas somaticas abiertas del GDC (transcrito canonico, impacto HIGH/MODERATE); MSI-alto se define como puntuacion MANTIS de al menos 0,6; el subtipo basal-like pancreatico es una llamada computacional a partir de ARN-seq bulk (diferencia entre la media z-score de 25 genes basal-like y 25 clasicos de Moffitt et al. 2015) relativa a su cohorte y restringida al conjunto ductal consenso de TCGA-PAAD (n=146) y a pacientes de CPTAC-PDA con llamadas de mutacion. El grado es G3-G4 frente a G1-G2 asignado por patologo en TCGA-PAAD. Las etiquetas KRAS, TP53 y SMAD4 son exclusivas de TCGA-PAAD porque las llamadas de CPTAC-PDA provienen de secuenciacion mas profunda y con seleccion de pureza (KRAS 90 % frente a 60 % en TCGA-PAAD), lo que indica ruido de etiqueta en las llamadas de TCGA para muestras de baja pureza o no ductales. El conjunto de entrenamiento pancreatico agrupa TCGA-PAAD y CPTAC-PDA (solo etiqueta de subtipo) con validacion cruzada de cinco pliegues sobre ambos. Para cada tumor y codificador se entrenan dos cabezales sobre los mismos pliegues (ABMIL y regresion logistica con pooling medio, L2 fija y sin early stopping), y se conserva el de mayor AUROC medio en validacion cruzada sobre todos los marcadores; esta regla se fijo antes de las ejecuciones.

## Capacidades

- Estimacion del estado de biomarcadores (mutaciones y subtipos) a partir de morfologia H&E en siete tipos de carcinoma.
- Estimacion del estado de biomarcadores a partir de expresion ARN-seq bulk (log2(TPM+1)).
- Fusion de lamina, expresion y variables clinicas con manejo explicito de modalidades ausentes.
- Verificacion de diagnostico de lamina: origen tisular, adenocarcinoma frente a carcinoma escamoso y tumor frente a normal.
- Estimacion de sospecha de malignidad en nodulos pulmonares de TC valorada por radiologos.
- Calibracion de probabilidades mediante escalado de temperatura y abstencion por split-conformal cuando la evidencia es insuficiente.
- Conjuntos de prediccion conformes en los cabezales de diagnostico.
- Evaluacion bajo condicion de serving con submuestreo de teselas (192 por lamina).

## Casos de uso

- Investigacion traslacional en oncologia: estimar el estado de EGFR, KRAS, STK11, KEAP1 o TP53 en cohortes de adenocarcinoma pulmonar a partir de laminas H&E de TCGA, usando los AUROC publicados y los intervalos bootstrap para dimensionar estudios.
- Priorizacion de muestras para secuenciacion: emplear la probabilidad calibrada y la tasa de abstencion de los cabezales de H&E para seleccionar laminas con alta evidencia de un biomarcador antes de confirmar por secuenciacion.
- Analisis de expresion bulk: aplicar los cabezales de regresion logistica sobre los 2000 genes mas variables para clasificar subtipos pancreaticos (basal-like frente a clasico) en cohortes con ARN-seq disponible.
- Control de calidad diagnostico: usar los cabezales de diagnostico para verificar origen tisular y distinguir adenocarcinoma de carcinoma escamoso en pipelines de patologia computacional.
- Triaje de nodulos pulmonares en TC: integrar la CNN 3D sobre cubos de 64 mm para estimar sospecha de malignidad en estudios LIDC-IDRI y comparar con valoraciones de radiologos.
- Fusion multimodal en estudios retrospectivos: combinar salidas de cabezales, edad, sexo y estadio mediante el stacker logistico, aprovechando el entrenamiento con modality-dropout para cohortes con datos incompletos.
- Reproduccion de lineas base: reutilizar el protocolo de validacion cruzada a nivel de paciente, el submuestreo por md5 y las lineas base de pooling medio y site-only para comparar nuevos cabezales contra un referencia fija.

## Benchmarks y rendimiento

Resultados publicados en la model card para adenocarcinoma pulmonar (caracteristicas Hibou-B, 444 pacientes, 33 centros de origen tisular):

| Biomarcador | Positivos / n | AUROC atencion [IC 95 %] | AUROC serving (192 teselas) | AUROC pooling medio | AUROC solo sitio | Diferencia vs pooling medio (p apareada) | Diferencia vs solo sitio (p apareada) | ECE | Tasa de abstencion |
|---|---|---|---|---|---|---|---|---|---|
| Mutacion activadora EGFR | 41 / 444 | 0,691 [0,602-0,773] | 0,695 [0,606-0,776] | 0,697 | 0,591 | -0,006 (p=0,61) | +0,100 (p=0,02) | 0,170 | 0,230 |
| Mutacion hotspot KRAS | 122 / 444 | 0,583 [0,526-0,638] | 0,599 [0,543-0,654] | 0,571 | 0,521 | +0,012 (p=0,32) | +0,063 (p=0,06) | 0,169 | 0,619 |
| KRAS G12C | 48 / 444 | 0,569 [0,486-0,648] | 0,578 [0,493-0,662] | 0,618 | 0,508 | -0,050 (p=0,94) | +0,060 (p=0,07) | 0,228 | 0,432 |
| Mutacion STK11 | 61 / 444 | 0,686 [0,605-0,764] | 0,669 [0,588-0,748] | 0,667 | 0,558 | +0,018 (p=0,30) | +0,128 (p=0,00) | 0,190 | 0,367 |
| Mutacion KEAP1 | 77 / 444 | 0,651 [0,587-0,716] | 0,649 [0,586-0,714] | 0,637 | 0,528 | +0,014 (p=0,32) | +0,123 (p=0,00) | 0,195 | 0,484 |
| Mutacion TP53 | 220 / 444 | 0,698 [0,648-0,748] | 0,690 [0,640-0,740] | 0,725 | 0,518 | -0,027 (p=0,92) | +0,179 (pendiente de completar en la informacion disponible) | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks para el resto de cohortes (colorrectal, pancreatico, mama, prostata, gastrico, endometrial), para los cabezales de expresion, para la fusion multimodal, para los cabezales de diagnostico ni para el modelo de nodulo en TC. Tampoco se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los cabezales son ligeros, pero la extraccion de embeddings de teselas requiere ejecutar Hibou-B u H-optimus-0 sobre cada tesela (224 px), lo que domina el coste.
- GPU recomendadas: no disponible. Para los codificadores de patologia congelados se necesita una GPU con memoria suficiente para procesar lotes de teselas; la CNN 3D de nodulos (aproximadamente 0,9 GMAC por recorte) es de bajo coste.
- Cabeza en GPU de consumo: no disponible; depende del codificador de teselas elegido y del tamano de lote, no de los cabezales.
- Opciones de despliegue: no disponible (libreria PyTorch; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (cabezales de biomarcadores sobre codificadores de patologia congelados) ni datos de rendimiento de alternativas. Las lineas base internas reportadas (pooling medio y solo sitio) se recogen en la tabla de benchmarks, pero no constituyen modelos externos comparables.

## Limitaciones y advertencias

- Uso exclusivo en investigacion: no es un dispositivo medico y no debe emplearse para decisiones clinicas.
- Rendimiento modesto en varios biomarcadores: AUROC entre 0,569 y 0,698 en adenocarcinoma pulmonar, con intervalos de confianza amplios en marcadores de baja prevalencia (por ejemplo, EGFR con 41 positivos).
- Tasas de abstencion elevadas: hasta 0,619 para KRAS hotspot, lo que limita la cobertura practica.
- Calibracion imperfecta: ECE entre 0,169 y 0,228 en los marcadores reportados.
- Etiquetas con ruido potencial: las llamadas somaticas de TCGA-PAAD para KRAS, TP53 y SMAD4 presentan posible ruido en muestras de baja pureza o no ductales, segun la propia model card.
- Etiquetas computacionales: MSI-alto (MANTIS >= 0,6) y subtipo basal-like pancreatico son llamadas computacionales, no ensayos clinicos; el subtipo basal-like es relativo a su cohorte y restringido al conjunto ductal consenso.
- Dependencia de cohortes publicas: el entrenamiento y la validacion se apoyan en TCGA, CPTAC-3 y LIDC-IDRI, con submuestreos reproducibles, lo que puede limitar la generalizacion a otras poblaciones y flujos de trabajo.
- Sin datos de sesgo demografico ni de equidad: no disponible en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial del codigo y pesos, pero la etiqueta research-use-only y la ausencia de validacion clinica desaconsejan cualquier aplicacion en produccion sanitaria.
- No es un modelo linguistico: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhumika-tewari-282006/mad-rec-biomarker-heads
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
