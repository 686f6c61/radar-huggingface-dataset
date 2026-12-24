# jonbaldie/ledger-200m

## Resumen
Ledger-200M es un autoencoder denso de 200 millones de pesos desarrollado por jonbaldie que comprime cuatro informes trimestrales de un banco estadounidense (128 campos FDIC) en un codigo latente de 64 numeros. Su objetivo es la reduccion de dimensionalidad sobre datos tabulares financieros, corrigiendo la reconstruccion que produce el analisis de componentes principales (PCA) de rango 64. Se publica como un binario de pesos de 800 MB (0,8 GB en el repositorio) junto a un CLI en C11 que no requiere Python para inferir.

El modelo se entrena con 65.586 ejercicios banco-ano completos de 6.179 bancos estadounidenses entre 2010 y 2023, procedentes de FDIC BankFind. Sobre 432 bancos retenidos de 2025 reduce el error cuadratico medio un 28,64 % frente a PCA de rango 64 (0,00104027 frente a 0,00145769).

Es relevante para quien trabaje con series financieras regulatorias y necesite representaciones compactas para clustering, deteccion de anomalias o modelado posterior, pero no es un modelo de lenguaje: no genera texto ni admite prompts. Su interes practico esta en ser una alternativa ligera (inferencia en C, sin GPU obligatoria) a metodos lineales de reduccion de dimensionalidad sobre datos contables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder denso (red neuronal no transformer) con correccion sobre PCA de rango 64 |
| Parametros totales | 200 millones de pesos (aproximadamente, segun nombre y model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de 128 valores tabulares por banco-ano) |
| Tipos de cuantizacion | No disponible (pesos en formato binario propio `model.bin`) |
| Idiomas soportados | No aplica (modelo tabular; sin capacidades linguisticas) |
| Licencia | No disponible |
| Formato de pesos | Binario propio `model.bin` (800 MB), sin safetensors ni GGUF |

## Arquitectura y entrenamiento
Ledger-200M es un autoencoder denso que toma 128 importes (32 campos FDIC repetidos para marzo, junio, septiembre y diciembre de un ejercicio) y los proyecta a un codigo latente de 64 numeros. La reconstruccion combinada con PCA de rango 64 sobre los 128 valores transformados y estandarizados reduce el error respecto a PCA puro. El entrenamiento se realiza durante cuatro pasadas sobre 65.586 ejercicios banco-ano de 6.179 bancos estadounidenses (2010-2023) obtenidos de FDIC BankFind.

Los campos de entrada incluyen magnitudes de balance y resultados como ASSET, CHBAL, LNLSNET, DEP, EQ, INTINC, NETINC, entre otros, en miles de dolares y con ingresos y gastos acumulados del ano. No se reporta uso de RLHF, DPO ni tecnicas de ajuste por preferencias, dado que no es un modelo generativo. La innovacion destacable es el enfoque hibrido PCA + red densa y la distribucion de inferencia como programa C11 (`ledger.c`) compilable con `cc -O3 -std=c11`, sin dependencias de frameworks de aprendizaje profundo.

## Capacidades
- Compresion de cuatro informes trimestrales bancarios (128 importes) en un codigo de 64 numeros mediante el subcomando `encode`.
- Reconstruccion de los 128 importes originales a partir del codigo latente mediante `decode` y `reconstruct`.
- Reduccion de dimensionalidad que mejora el error de PCA de rango 64 un 28,64 % en MSE sobre bancos retenidos de 2025.
- Ejecucion local en CPU con un unico binario compilado en C11 y enlace con `libm`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, capacidades multilingues ni modo "thinking".
- Entrada estricta: una fila CSV sin cabecera por banco y ano, con los 128 importes en el orden documentado.

## Casos de uso
- Deteccion de anomalias regulatorias: codificar los informes trimestrales de un banco en 64 numeros y comparar la distancia frente a la distribucion de codigos de bancos comparables para marcar ejercicios atipicos antes de una inspeccion.
- Clustering de entidades financieras: agrupar bancos por su codigo latente de 64 dimensiones para segmentar por perfil de balance sin usar las 128 variables originales.
- Modelado predictivo posterior con features compactas: alimentar modelos de riesgo o de prevision con el codigo de 64 numeros en lugar de los 128 importes, reduciendo dimensionalidad y ruido de entrada.
- Reconstruccion exploratoria de series historicas: comprobar la coherencia de un ejercicio reconstruido frente al original mediante `reconstruct`, util para validar pipelines de ingesta antes de un proceso contable.
- Analisis de sensibilidad sobre carteras de credito: cuantificar cuanto cambia el codigo latente al modificar campos como LNLSNET o LNATRES, util para simulaciones de estres simplificadas.
- Prototipado rapido en entornos sin GPU: integrar el binario `ledger` en scripts de shell o pipelines de datos en servidores modestos, aprovechando la compilacion en C11 y la ausencia de dependencias Python.
- Educacion e investigacion en reduccion de dimensionalidad: usar el par PCA + autoencoder como ejemplo reproducible de mejora sobre metodos lineales en datos tabulares financieros (codigo y pesos abiertos en el repositorio).

## Benchmarks y rendimiento
Datos publicados en la model card sobre 432 bancos retenidos de 2025:

| Metodo | MSE (128 importes transformados y estandarizados) |
|---|---|
| Ledger-200M (autoencoder 200M) | 0,00104027 |
| PCA de rango 64 | 0,00145769 |
| Mejora relativa | -28,64 % |

Ejemplo de reconstruccion en la muestra: el primer valor reconstruido es el activo de marzo de 2025 en miles de USD, con 150,79 millones de dolares reconstruidos frente a 156,28 millones reportados por el banco. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica en el flujo documentado; la inferencia se realiza en CPU mediante `ledger.c` compilado en C11.
- GPU recomendadas: no disponibles ni necesarias para el CLI publicado; no se documenta soporte GPU.
- Cabe en consumer GPU: no disponible (no se ofrece ruta GPU documentada).
- Opciones de despliegue: binario C11 (`./ledger encode|decode|reconstruct model.bin`) y compilacion con `cc -O3 -std=c11`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Requisito de almacenamiento: pesos `model.bin` de 800 MB y repositorio de 0,8 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de entrada / salida | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ledger-200M | Autoencoder denso + PCA | 128 -> 64 -> 128 | MSE 0,00104027 en 432 bancos (2025) | No disponible | Hugging Face (jonbaldie/ledger-200m) y GitHub |
| PCA de rango 64 | Lineal (componentes principales) | 128 -> 64 -> 128 | MSE 0,00145769 en el mismo conjunto | Depende de la implementacion | Implementacion estandar (scikit-learn, NumPy) |
| Otros autoencoders tabulares financieros | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias
- La compresion es con perdida: los importes decodificados pueden cambiar de signo o violar identidades contables. Los informes originales son la fuente autoritativa.
- Los resultados solo estan validados en bancos estadounidenses; no se ha probado con otras empresas ni con entidades de otras jurisdicciones.
- El modelo no es un modelo de lenguaje: no admite prompts, generacion de texto ni tool calling; usarlo fuera de la tarea tabular no esta soportado.
- Decodificar con un checkpoint distinto de `model.bin` puede alterar silenciosamente los importes; debe verificarse la SHA-256 (prefijo `45aa2634a836`) del fichero de pesos.
- Sin licencia declarada: no hay permiso explicito para uso comercial y cualquier despliegue en produccion queda sujeto a aclarar la licencia con el autor.
- No se documentan sesgos, riesgos de alucinacion ni idiomas aplicables porque el modelo no genera contenido textual.
- La entrada debe respetar exactamente el orden y formato de los 32 campos FDIC (miles de USD, ingresos y gastos anuales acumulados); cualquier desviacion produce reconstrucciones incorrectas.
- Al ser un modelo pequeno, no hay garantia de generalizacion a periodos fuera de 2010-2025 ni a cambios regulatorios de los campos FDIC.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jonbaldie/ledger-200m
- Codigo fuente C11: https://huggingface.co/jonbaldie/ledger-200m/resolve/main/ledger.c
- Pesos (`model.bin`, 800 MB): https://huggingface.co/jonbaldie/ledger-200m/resolve/main/model.bin
- Ejemplo CSV: https://huggingface.co/jonbaldie/ledger-200m/resolve/main/example.csv
- Suma SHA-256 de los pesos: https://huggingface.co/jonbaldie/ledger-200m/resolve/main/model.sha256
- Repositorio GitHub: https://github.com/jonbaldie/ledger-200m
- Registro de evaluacion: https://github.com/jonbaldie/ledger-200m/blob/main/research/records/evaluation.json
- Guia del CLI: https://github.com/jonbaldie/ledger-200m/blob/main/docs/USAGE.md
- Instrucciones de entrenamiento: https://github.com/jonbaldie/ledger-200m/blob/main/research/README.md
- Documentacion de campos FDIC: https://api.fdic.gov/banks/docs/risview_properties.yaml
- Informes financieros FDIC BankFind: https://banks.data.fdic.gov/bankfind-suite/financialreporting/report
