# GuanrongHuang/ElastiMPNN

## Resumen

ElastiMPNN es una red neuronal de paso de mensajes (MPNN, *Message-Passing Neural Network*) ligera disenada para predecir la flexibilidad absoluta de proteinas en forma de valores RMSF (*Root Mean Square Fluctuation*). Lo desarrolla Andrew Huang (usuario GuanrongHuang) y se publica bajo licencia MIT. El modelo ha demostrado eficacia prediciendo RMSF tanto en conjuntos derivados de simulaciones de dinamica molecular (MD) como de RMN.

El repositorio de Hugging Face funciona como copia de seguridad en la nube de los pesos y los valores de calibracion que acompanan al codigo del repositorio de GitHub del proyecto. No es un modelo de lenguaje ni un modelo multimodal: es una herramienta de bioinformatica orientada a la prediccion estructural, por lo que las filas de la tabla de especificaciones relacionadas con LLM no aplican y se marcan como no disponibles.

Su relevancia radica en que ofrece una alternativa muy ligera frente a metodos mas pesados para estimar movilidad residual por residuo en proteinas, lo que resulta util en cribado estructural, analisis de estabilidad y priorizacion experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Message-Passing Neural Network (MPNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de estructura, no de secuencia de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo biologico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

ElastiMPNN emplea una arquitectura de tipo MPNN, un esquema de grafos donde los nodos representan residuos u entidades estructurales y los mensajes se propagan por aristas locales definidas por la geometria de la proteina. El modelo produce prediciones de RMSF absoluto por residuo, es decir, el desplazamiento cuadratico medio esperado, no solo un ranking relativo de movilidad.

La informacion disponible no detalla el numero de capas, dimensiones ocultas, funciones de activacion, ni el volumen o composicion exacta de los datos de entrenamiento. Tampoco se publican datos sobre el proceso de calibracion, aunque el autor menciona que el repositorio incluye valores de calibracion para ajustar las salidas a RMSF absoluto tanto en conjuntos MD como RMN. El articulo asociado esta "in progress", segun la model card.

## Capacidades

- Prediccion de RMSF absoluto por residuo en proteinas.
- Evaluado con eficacia en conjuntos derivados de simulaciones de dinamica molecular.
- Evaluado con eficacia en conjuntos derivados de experimentos de RMN.
- Calibracion especifica para convertir salidas del modelo a RMSF absoluto.
- No soporta generacion de texto ni razonamiento linguistico.
- No soporta tool calling, function calling ni agentes.
- No incluye capacidades multilingues.
- No dispone de modo de pensamiento ni capacidades multimodales.

## Casos de uso

- Analisis de estabilidad estructural de proteinas: predecir regiones con alta movilidad residual para evaluar posibles puntos de degradacion o desplegamiento.
- Cribado de variantes o mutantes: estimar el impacto de mutaciones en la flexibilidad local antes de recurrir a simulaciones MD, gracias a la ligereza del modelo.
- Priorizacion experimental para RMN: seleccionar residuos con mayor movilidad esperada como candidatos para experimentos de relajacion.
- Complemento de simulaciones de dinamica molecular: generar expectativas rapidads de RMSF que sirvan de punto de partida o validacion cruzada frente a trayectorias MD costosas.
- Analisis estructural de complejos: explorar la flexibilidad de regiones interfaciales para inferir sitios de union o dominios flexibles.
- Estudio de regiones intrinsecamente desordenadas: cuantificar la movilidad de segmentos con baja estructura secundaria.
- Investigacion bioinformatica reproducible: al ser MIT y tener pesos distribuidos junto con valores de calibracion, puede integrarse en pipelines academicos sin friccion legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo se describe como ligero, lo que sugiere que puede ejecutarse en CPU, aunque no se proporcionan cifras concretas de memoria.
- No se especifica VRAM estimada para inferencia.
- No se indican GPU recomendadas ni si cabe en GPU de consumo.
- Opciones de despliegue: el autor distribuye pesos y calibracion a traves del repositorio de GitHub (https://github.com/GuanrongHuang/ElastiMPNN/), por lo que el flujo de ejecucion depende del codigo de ese proyecto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre modelos comparables en la fuente proporcionada. El prostata de bioinformatica que estiman RMSF incluye metodos basados en simulacion MD completa, modelos de redes neuronales especificos de proteinas y metodos basados en elastic network models, pero no se dispone de datos de rendimiento de ElastiMPNN para realizar una comparativa rigurosa.

## Limitaciones y advertencias

- La model card no detalla sesgos, sesgos de dataset ni dominios de aplicabilidad, por lo que debe validarse antes de uso en produccion cientifica.
- Riesgo de error en regiones de la proteina no representadas en el conjunto de entrenamiento; no hay informe publico de cobertura.
- El modelo esta calibrado para MD y RMN; extrapolar a otras fuentes de RMSF puede reducir la precision.
- La licencia MIT permite uso comercial, pero el articulo esta "in progress", asi que no existe documentacion formal de evaluacion exhaustiva.
- No hay garantias de compatibilidad con versiones concretas de librerias; el usuario debe remitirse al repositorio de GitHub.
- El repositorio de Hugging Face se anuncia como copia de seguridad y no como canal principal de desarrollo, por lo que puede no contener siempre la ultima version.

## Enlaces

- Hugging Face: https://huggingface.co/GuanrongHuang/ElastiMPNN
- GitHub del proyecto: https://github.com/GuanrongHuang/ElastiMPNN/
- Paper: no disponible ("in progress" segun la model card)
