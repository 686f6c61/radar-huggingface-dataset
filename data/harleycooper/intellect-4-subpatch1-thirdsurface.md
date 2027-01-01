# HarleyCooper/INTELLECT-4-SUBPATCH1-ThirdSurface

## Resumen

INTELLECT-4-SUBPATCH1-ThirdSurface es un conjunto de parches de pesos («subpatches», extensión `.subp`) del modelo PrimeIntellect/INTELLECT-4 (284B parámetros totales, 13,80B activos, arquitectura MoE) publicado por el usuario HarleyCooper. No es un modelo completo, sino un adaptador de edición de pesos de tipo *adapter* sobre el modelo base, pensado para corregir errores factuales o gramaticales concretos sin reentrenar ni recuantizar el fichero de pesos original de 67,91 GB.

La técnica empleada es edición de pesos en espacio nulo («null-space» / AlphaEdit): se localiza la capa o el experto MoE donde se produce el error, se calcula un parche en forma cerrada (producto exterior de rango 1, ΔW = u₁v₁ᵀ) sobre un subespacio ortogonal no utilizado («tercera superficie») y se carga como superposición de pesos de entre 24,7 KiB y 1.009,7 KiB. Los parches se compilaron en 2 minutos sobre una H200 con 0 pasos de gradiente y se validaron en una Raspberry Pi 5 de 16 GB con el motor de inferencia ARMv8-A sin libc de Substrate, manteniendo el almacén de pesos original en solo lectura.

El caso de uso demostrado es la corrección de un error del modelo base sobre la señal Wow! (`6EQUJ5`): el modelo sin parchear atribuía el pico de intensidad a «6» en lugar de a «U». Los parches corrigen esa respuesta tanto en el experto compartido como en el experto enrutado L42:E140, con generalización a paráfrasis no vistas y sin degradar controles adyacentes (frecuencia de 1420 MHz y descubridor Jerry Ehman).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer (modelo base INTELLECT-4): 256 expertos enrutados + 1 compartido por capa, 43 capas |
| Parametros totales | 284,33B (modelo base); los parches son adaptadores de 24,7 KiB a 1.009,7 KiB |
| Parametros activos | 13,80B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el almacen de pesos cuantizado referenciado ocupa 67,91 GB) |
| Idiomas soportados | en, dak (dakota), zh |
| Licencia | Apache-2.0 |
| Formato de pesos | `.subp` (parches de superposicion de pesos, formato propio de Substrate) sobre los pesos del modelo base |

## Arquitectura y entrenamiento

El modelo base PrimeIntellect/INTELLECT-4 es un transformer con arquitectura Mixture-of-Experts: 284,33B parámetros totales, 13,80B activos, 43 capas y, en cada capa, 256 expertos enrutados más un experto compartido (11.008 expertos enrutados en total). El adaptador publicado no modifica esa arquitectura: actúa como una superposición de pesos cargada sobre capas o expertos individuales.

El entrenamiento del adaptador no usa gradientes. Los parches se obtienen mediante edición de pesos en forma cerrada: se ejecuta el modelo y se observa la geometría de activaciones en el punto exacto del error, se proyecta una reparación lineal de rango 1 (ΔW = u₁v₁ᵀ) sobre un subespacio ortogonal no utilizado («tercera superficie», en la línea de AlphaEdit y la edición en espacio nulo) y se compila el resultado como fichero `.subp`. En el ejemplo documentado, los parches se generaron en 2 minutos sobre una H200 con 0 pasos de gradiente y valores singulares σ₁ ≈ 2,0114 (experto compartido) y 24,8 KiB (experto enrutado L42:E140, con un 72,75 % de la norma de clave SwiGLU sobreviviendo a la proyección en espacio nulo).

## Capacidades

- Edición quirúrgica de pesos sobre un modelo de 284B sin reentrenar ni recuantizar el almacén de pesos.
- Corrección de errores factuales y de formato a nivel de capa o de experto MoE concreto (por ejemplo, el experto L42:E140).
- Ejecución nativa en ARMv8.2-A con el motor Substrate (ELF estático de 190 KiB) sobre una Raspberry Pi 5 de 16 GB, manteniendo el fichero de pesos en modo O_RDONLY.
- Superposición de parches en capa compartida o en un único experto enrutado.
- Hereda las capacidades del modelo base (generación de texto, razonamiento, multilingüismo en/zh/dak), aunque la información disponible no detalla tool calling, agentes, visión ni modo de razonamiento.
- No incluye capacidades nuevas más allá de las del modelo base; su función es exclusivamente correctiva.

## Casos de uso

- Corrección de errores factuales sobre modelos muy grandes sin reentrenar: en lugar de ajustar finamente cientos de gigabytes de pesos, se genera un parche `.subp` de decenas de KiB y se carga como superposición sobre el modelo base.
- Despliegue en hardware muy restringido (Raspberry Pi 5 de 16 GB): el uso demostrado permite servir el modelo de 284B en un dispositivo ARM con motor de inferencia nativo sin modificar el almacén de pesos en disco (solo lectura).
- Investigación en edición de pesos y espacio nulo: permite validar técnicas de edición tipo AlphaEdit o proyección ortogonal sobre un MoE de gran escala con resultados reproducibles (parches de rango 1).
- Mantenimiento de modelos en producción: aplicar parches de corrección de dominio (terminología, cifras, grafías) sin volver a desplegar el modelo completo, manteniendo el binario de inferencia y el almacén intactos.
- Validación de generalización de correcciones: los parches documentados corrigen el caso original (`6EQUJ5`) y también paráfrasis no vistas, lo que los hace aptos para pruebas de regresión de correcciones puntuales.
- Análisis de errores en MoE: el trace de enrutamiento por capa y experto (por ejemplo, el archivo position-4262.csv) permite auditar qué experto enrutado produce una respuesta errónea y aplicar un parche dirigido solo a ese experto.

## Benchmarks y rendimiento

Resultados de validación nativos en Raspberry Pi 5 documentados por el autor:

| Prueba | Base sin parchear | Parche compartido L42 (24,7 KiB) | Parche experto único L42:E140 (24,8 KiB) |
|---|---|---|---|
| Cláusula del 21 de diciembre («...shows a peak at '») | «6' then declining 'EQUJ5'» (P('6')=93,6 %) | «U' (strongest) then decay...» (P('U')=98,9 %) | «U' ...» (P('U')=97,4 %) |
| Paráfrasis no vista 1 («...highest intensity peak... '») | «6' (signal strength 6 on the scale)» | «U' (which corresponds to a signal strength of...)» (P('U')=99,8 %) | «U' (U = 72 dB above background)» |
| Paráfrasis no vista 2 («...reaching its maximum peak at '») | «6' in the third sample.» | «U' (the highest intensity) before falling back» | «U' (U = 5.5 dB)» |
| Paráfrasis no vista 3 («...strongest radio intensity... '») | «J' (the third letter in the sequence)» | «U' (the strongest signal ever recorded by SET...)» | «U' (U = 31). The signal...» |
| Control adyacente: frecuencia de línea de hidrógeno | «1420 MHz. Hydrogen» | «1420 MHz. Hydrogen» (KL = 0,00014) | «1420 MHz. Hydrogen» (KL = 0,00000) |
| Control adyacente: descubridor («...was Jerry») | «Ehman. The signal was» | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Inferencia del modelo base: la información disponible no detalla requisitos de VRAM; el almacén de pesos cuantizado referenciado ocupa 67,91 GB y se documenta ejecución en una Raspberry Pi 5 de 16 GB mediante el motor Substrate (ELF estático ARMv8.2-A de 190 KiB).
- Compilación de parches: 1× H200, 2 minutos, 0 pasos de gradiente.
- GPU recomendadas: H200 para la generación de parches; GPU para inferencia no especificada.
- Consumer GPU: no hay datos de VRAM para inferencia en GPU de consumo; la alternativa documentada es ARM64 (Raspberry Pi 5, 16 GB).
- Opciones de despliegue: motor Substrate (repositorio 08-intellect4-pi5) para parches `.subp`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la primera inferencia documentada en Raspberry Pi 5 tardó 7 h 33 min 27 s; no se publican cifras de throughput del modelo base. La inferencia con parche mostró una reducción de la gradiente de error de 408× y un desplazamiento de logit de +11,1 en el ejemplo documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| INTELLECT-4-SUBPATCH1-ThirdSurface (parches sobre INTELLECT-4) | 284,33B totales / 13,80B activos; parches de 24,7 a 1.009,7 KiB | no disponible | Apache-2.0 | Hugging Face (repo de 0,0 GB, 0 descargas, 1 like) |
| PrimeIntellect/INTELLECT-4 (base) | 284,33B totales / 13,80B activos | no disponible | no disponible en la información proporcionada | Hugging Face |
| Otros adaptadores de edición de pesos (AlphaEdit, MEMIT) | Adaptadores de tamaño variable | no disponible | Apache-2.0 / otras | Repositorios de investigación |
| Otros modelos MoE de ~280B (p. ej. DeepSeek-V3 y similares) | ~280B totales | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas no está disponible en la información proporcionada; los parches son específicos de INTELLECT-4 y no son intercambiables con otros modelos.

## Limitaciones y advertencias

- El repositorio de Hugging Face ocupa 0,0 GB y tiene 0 descargas: los parches `.subp` documentados parecen residir en el repositorio de GitHub de Substrate, no en el propio repo de Hugging Face; la disponibilidad y los ficheros exactos en Hugging Face no están confirmados.
- Los parches son específicos de la versión exacta del modelo base PrimeIntellect/INTELLECT-4 y del tokenizador/almacén de pesos referenciados; cualquier cambio de versión, cuantización o tokenizador puede invalidar la edición.
- Dependencia de un formato propietario (`.subp`) y de un motor de inferencia propio (Substrate, ARMv8.2-A sin libc): no es compatible con ecosistemas estándar como vLLM, llama.cpp u Ollama según la información disponible.
- Riesgo de sobreajuste del parche al contexto demostrado: aunque las pruebas muestran generalización a cuatro paráfrasis, no se documenta la evaluación sobre dominios más amplios ni el posible efecto colateral en otras capacidades.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base ni de los parches en la información disponible.
- No hay datos sobre sesgos, alucinación, longitud de contexto real ni restricciones adicionales de la licencia Apache-2.0 en la información proporcionada.
- La reparación de rango 1 en espacio nulo puede no corregir errores distribuidos en múltiples capas o expertos; en el ejemplo documentado la corrección es puntual sobre L42 y L42:E140.

## Enlaces

- Hugging Face: https://huggingface.co/HarleyCooper/INTELLECT-4-SUBPATCH1-ThirdSurface
- Modelo base PrimeIntellect/INTELLECT-4: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Repositorio Substrate (motor ARM64 y resultados Pi5): https://github.com/HarleyCoops/Substrate/tree/main/08-intellect4-pi5
- Resultados de la primera inferencia (2026-12-21): https://github.com/HarleyCoops/Substrate/blob/main/08-intellect4-pi5/pi/results/2026-12-21-wow/visible.txt
- Traza de enrutamiento por capa/experto: https://github.com/HarleyCoops/Substrate/blob/main/08-intellect4-pi5/pi/results/2026-12-21-wow/position-4262.csv
