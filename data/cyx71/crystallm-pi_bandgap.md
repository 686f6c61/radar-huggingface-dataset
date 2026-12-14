# cyx71/CrystaLLM-pi_bandgap

## Resumen

CrystaLLM-pi_bandgap es un modelo generativo condicional disenado para el diseno inverso de materiales cristalinos inorganicos. Lo desarrolla el grupo de investigacion de Bone et al. en el University College London (UCL) y se distribuye como un fine-tuning del modelo base `c-bone/CrystaLLM-pi_base`. El modelo resuelve un problema central en ciencia de materiales: dado un conjunto de propiedades fisicas objetivo (band gap y energia por encima del hull convexo), generar estructuras cristalinas candidatas en formato CIF (Crystallographic Information File) que las satisfagan.

Tecnicamente es un transformer autoregresivo decoder-only basado en la arquitectura GPT-2, con aproximadamente 61,6 millones de parametros. Su innovacion principal es el mecanismo de atencion Property-Key-Value (PKV), que condiciona la generacion de la estructura cristalina sobre los valores escalares de las propiedades deseadas. Esto convierte el problema de diseno inverso en una tarea de generacion condicionada de texto, tratando la sintaxis CIF como el "lenguaje" que el modelo aprende a producir.

El modelo es relevante porque ofrece una via rapida y de bajo coste computacional para explorar el espacio quimico de materiales inorganicos con propiedades electronicas y termodinamicas objetivo, un paso previo a la validacion mediante DFT y a cualquier intento de sintesis. Su tamano reducido (0,2 GB en el repositorio) permite ejecutarlo en hardware modesto, lo que lo hace accesible para laboratorios de investigacion sin grandes infraestructuras de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo decoder-only (GPT-2) con atencion Property-Key-Value (PKV) |
| Parametros totales | 61.613.568 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (sintaxis CIF) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en un transformer decoder-only de tipo GPT-2 con atencion causal estandar, modificado para incorporar el mecanismo Property-Key-Value (PKV), denominado "Prefix attention" en el preprint asociado. Este mecanismo introduce las propiedades objetivo (band gap en eV y energia por encima del hull convexo en eV/atom) como claves y valores adicionales en la atencion, de modo que cada token generado de la estructura CIF atiende simultaneamente al contexto previo y a las condiciones de propiedad deseadas. El resultado es una generacion condicionada que respeta los valores objetivo durante todo el proceso autoregresivo.

El fine-tuning se realizo sobre el dataset `c-bone/mpdb-2prop_clean`, derivado de la base de datos Materials Project y restringido a estructuras inorganicas con las dos propiedades objetivo anotadas. El modelo base `c-bone/CrystaLLM-pi_base` aporta el conocimiento estructural previo, y este fine-tuning especializa la generacion hacia el condicionamiento por band gap y estabilidad termodinamica. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion condicionada de estructuras cristalinas inorganicas en formato CIF a partir de valores objetivo de band gap y energia por encima del hull convexo.
- Generacion de parametros de celda y posiciones atomicas coherentes con la simetria y la composicion quimica.
- Modelado de la relacion estructura-propiedad para materiales inorganicos, aprendida de la base de datos Materials Project.
- Generacion autoregresiva de texto con sintaxis CIF valida (sujeta a validacion posterior).
- Condicionamiento multi-propiedad simultaneo mediante el mecanismo PKV.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM de proposito general.
- Capacidades multilingues limitadas al ingles y a la sintaxis CIF; no es un modelo de lenguaje natural.
- No dispone de modo de razonamiento explicito (thinking mode), vision ni audio.

## Casos de uso

- Descubrimiento de materiales con band gap objetivo: el investigador introduce un band gap deseado (por ejemplo, 1,5 eV para aplicaciones fotovoltaicas) y el modelo genera candidatos estructurales que el equipo filtra y valida posteriormente con DFT.
- Cribado de materiales termodinamicamente estables: usando la energia por encima del hull convexo como condicion, el modelo propone estructuras cercanas al equilibrio, reduciendo el numero de calculos DFT necesarios en la fase de cribado.
- Exploracion de espacio quimico en regiones poco muestreadas: el modelo permite generar hipotesis estructurales en zonas del espacio de propiedades donde la base de datos es dispersa, que luego se contrastan experimental o computacionalmente.
- Generacion de datasets sinteticos para entrenamiento: las estructuras generadas pueden servir como datos aumentados para entrenar otros modelos de prediccion de propiedades, tras validacion.
- Prototipado rapido en laboratorios con recursos limitados: su tamano de 61,6 millones de parametros y su repositorio de 0,2 GB permiten ejecutarlo en una GPU de consumo, lo que facilita la experimentacion a grupos sin clústeres dedicados.
- Estudio de relaciones estructura-propiedad: el modelo puede usarse para generar pares estructura-propiedad controlados y analizar correlaciones, por ejemplo, como varia la topologia cristalina al fijar el band gap y variar la estabilidad objetivo.
- Educacion e investigacion metodologica: sirve como caso de estudio de generacion condicionada aplicada a ciencia de materiales, con notebooks de ejemplo disponibles en el repositorio del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 61,6 millones de parametros, la inferencia en precision completa (fp32) requiere aproximadamente 0,25 GB de VRAM; en fp16, alrededor de 0,13 GB. El repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente. Una RTX 3060, RTX 4060 o superior ejecuta el modelo sin problemas. Tambien funciona en CPU para generacion puntual.
- Cabe holgadamente en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria nativa del modelo), text-generation-inference (el modelo esta etiquetado como compatible con endpoints), y en general cualquier runtime que cargue safetensors de GPT-2. No se documentan pesos GGUF ni soporte explicito de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia muy baja en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CrystaLLM-pi_bandgap | 61,6 M | 1024 tokens | Generacion condicionada de estructuras cristalinas | MIT | Hugging Face |
| CrystaLLM-pi_base | no disponible | no disponible | Generacion de estructuras cristalinas (base) | no disponible | Hugging Face |
| Modelos generativos de materiales de proposito general | no disponible | no disponible | Generacion de estructuras | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo con otros modelos de generacion de materiales, por lo que la comparativa se limita a la relacion con su modelo base y a la ausencia de alternativas documentadas con metricas.

## Limitaciones y advertencias

- Sesgo de distribucion de entrenamiento: el modelo se entrena sobre Materials Project y rinde mejor en regiones bien representadas (por ejemplo, band gaps cercanos a 0 eV); el rendimiento decae en zonas dispersas del espacio de propiedades.
- Validez estructural: al ser un modelo autoregresivo de lenguaje, puede generar CIFs sintacticamente incorrectos o estructuras quimicamente implausibles; requiere validacion posterior obligatoria.
- Alucinacion: puede proponer composiciones "novedosas" que son termodinamicamente inestables; las estructuras generadas deben validarse con DFT u otros metodos de simulacion antes de intentar sintesis.
- Limite de contexto: la ventana de 1024 tokens restringe la generacion fiable a celdas unitarias de aproximadamente 20 atomos o menos.
- Solo materiales inorganicos: no esta entrenado para materiales organicos.
- Sistemas desordenados: no maneja de forma nativa ocupaciones parciales; genera estructuras ordenadas.
- Uso en produccion: es un artefacto de investigacion, no un sistema listo para despliegue productivo.
- Idioma: el modelo trabaja con sintaxis CIF y documentacion en ingles; no es un modelo de lenguaje natural multilingue.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre la validez cientifica de las estructuras generadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyx71/CrystaLLM-pi_bandgap
- Modelo base: https://huggingface.co/c-bone/CrystaLLM-pi_base
- Repositorio GitHub: https://github.com/C-Bone-UCL/CrystaLLM-pi
- Paper (arXiv:2511.21299): https://arxiv.org/abs/2511.21299
- Dataset: https://huggingface.co/datasets/c-bone/mpdb-2prop_clean
- Notebook de generacion: https://github.com/C-Bone-UCL/CrystaLLM-pi/blob/main/notebooks/T2_load_and_generate.ipynb
